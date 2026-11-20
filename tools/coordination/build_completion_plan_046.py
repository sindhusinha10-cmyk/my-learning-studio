#!/usr/bin/env python3
"""Build R2-046 proposed planning records only. Never changes existing story bytes."""
import hashlib
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'tools/coordination'))
from freeze_chief_inputs_040 import freeze

PKG = ROOT / 'work/design/remaining-work-046'
STORIES = ROOT / 'work/coordination-v1/data/stories'


def write(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, indent=2, ensure_ascii=True) + '\n')


def clean(text):
    return text.replace('\u2013', '-').replace('\u2014', '-')


COMMON = {
    'entry_criteria': [
        'Chief reconciles exact equivalent existing work and retains its owner/state/history; reuse accepted current evidence instead of doing it twice.',
        'Actual current input path/hash, governing scope, writer identity and different eligible reviewer are recorded. Missing authority blocks affected writes, not unrelated valid research.',
        'Execute only through existing canonical READY/dependency/serialized claim rules; PROPOSED metadata and this planning package grant no write permission.',
        'Before affected production, obtain required blueprint peer challenge, two actual eligible same-hash approvals and independent audit. Shared aliases or own children do not count.'
    ],
    'definition_of_done': [
        'Every positive and negative criterion has actual current-revision evidence with path/hash, executor, environment, result and reviewer disposition, or explicitly remains blocked.',
        'A different qualified real reviewer inspects the affected current source/artifact bytes, returns findings and independently retests repairs. Author/own-child approval cannot close the story.',
        'Canonical history links submission, reviewer findings, repair/retest, Chief handover and any required human approval without resetting submitted work.',
        'No required source, rights, browser, assistive technology, print or human check is marked passed from schema/tests/file presence; NOT_RUN cannot be accepted completion.'
    ],
    'continuity': [
        'Checkpoint source/page/claim/topic cursor, actual decisions/errors/tests, output hashes, next action and blocker owner through existing pool/mail/Studio. Preserve raw evidence.',
        'Use real supported authorized free children only, record actual cost/capability/input/output. Otherwise CHILD_UNAVAILABLE and actual eligible fallback; no paid retry, secrets discovery or imaginary agents.',
        'Keep source traceability separate from learner prose. Use question-led teaching and prerequisites, no forced word/image/question quota or repair narration.',
        'Material drift stops affected writes until legitimate correction and independent current-byte retest. Do not imply background wakes or work after this session.'
    ]
}

CROSS = [
    ('COMPLIANCE-MATRIX', 'F-COMPLIANCE', 'R2-042-EXAM-CLAIMS', 'Build a verifiable policy and exam-claim matrix',
     'As an exam learner, I want each syllabus, exam-pattern and policy claim tied to its actual authority so that unsupported exam advice is not presented as fact.',
     ['Map each governing Owner policy and claimed exam requirement to current artifact locations, exact official edition/date/page and actual responsible reviewer.', 'Separate teaching choices from official requirements; preserve US-02 then US-03 dependency and Auditor3 existing scope.'],
     ['Given a claimed exam pattern, when official evidence is absent or conflicts, then label the claim unverified and block its authoritative presentation.', 'Given a policy exception, when no actual authorized decision exists, then the matrix keeps it open with owner and next action.'],
     ['Official source and policy version matrix', 'Claim correction and unresolved-exception ledger']),
    ('PROBE-REPLAY', 'F-COMPLIANCE', 'R2-042-ISOLATED-TESTS', 'Replay hostile and regression probes independently',
     'As an independent auditor, I want repeatable probes against frozen real outputs so that test scripts cannot silently accept their own fixtures.',
     ['Use isolated scratch inputs and record commands, stdout/stderr, exit codes and environment; preserve manuscript and source bytes.', 'Test wrong hashes, absent submissions, invalid mail, unsafe IDs, stale approvals, author self-review and false positive fixtures against expected fail-closed results.'],
     ['Given a deliberately invalid fixture, when the probe runs, then it fails the affected gate and identifies the exact defect.', 'Given a changed candidate, when old test evidence is supplied, then current-byte retest is required.'],
     ['Independent raw probe runs', 'Defect-to-retest matrix']),
    ('DECISION-EXCEPTIONS', 'F-COMPLIANCE', 'R2-042-EXAM-CLAIMS', 'Reconcile exceptions without concealing required gates',
     'As the Owner, I want open exceptions and actual decisions preserved so that unresolved essential work cannot disappear from a release report.',
     ['Inventory pending source/scope/rights/capability decisions with exact affected artifacts, options, impact, authorized decision maker and next action.', 'Link actual Owner decisions and expiry/revalidation conditions; unavailable required checks remain BLOCKED, not NOT_APPLICABLE.'],
     ['Given a duplicate or superseded issue, when it is closed, then its original discussion and superseding evidence remain reachable.', 'Given an unresolved essential gate, when release is evaluated, then the affected release is blocked even if story counts look complete.'],
     ['Exception ledger', 'Decision evidence and affected release map']),
    ('VISUAL-NEEDS', 'F-VISUAL-EXPLAINABILITY', 'R2-015-VISUAL-PLAN', 'Resolve visual purpose against actual learner confusion',
     'As a learner, I want diagrams only where they clarify the real concept so that attractive images do not replace explanation.',
     ['For actual topic misconceptions compare text, timeline, map, table, diagram, authorized reuse and omit options; select with documented pedagogical reason.', 'Bind chosen placement to stable block IDs, sources, supported facts, uncertainty and accessible text equivalent; use existing043 thirteen-field image brief contract.'],
     ['Given a visual with no learning purpose or source support, when reviewed, then repair, replace or omit it with a reason rather than meeting a quota.', 'Given a map/date/event, when evidential support is incomplete, then uncertainty and geographic/time limits are visible.'],
     ['Purpose/placement decision map', 'Reviewed source-backed visual briefs']),
    ('VISUAL-OUTPUT-REVIEW', 'F-VISUAL-EXPLAINABILITY', 'R2-015-VISUAL-PLAN', 'Inspect actual authorized visual outputs and text twins',
     'As a reader using text or assistive technology, I want the same supported explanation as a sighted reader so that essential meaning is not locked inside images.',
     ['Before generation use actual separate brief review, rights and free-route authorization; after generation use actual different output reviewer and provenance.', 'Inspect labels, chronology, geography, legends, contrast, reading order and long description in actual served and printed contexts; SVG/reuse/omit remain valid choices.'],
     ['Given misleading or illegible output, when inspected, then reject it despite an approved brief or successful generation call.', 'Given unavailable authorized image capability, when needed, then record blocker or reviewed non-image alternative, never invent an output.'],
     ['Actual output and provenance receipt', 'Independent factual/accessible/print review']),
    ('FACT-OMISSION-CHALLENGE', 'F-VISUAL-EXPLAINABILITY', 'R2-015-OMISSION-REVIEW', 'Challenge missing facts and cross-modal contradictions',
     'As a learner, I want a separate critic to challenge omissions and contradictions so that plausible prose does not hide incomplete reasoning.',
     ['Use actual syllabus, questions, alternative books/editions and prerequisites to challenge chapter/topic coverage without treating a fixed library as exhaustive.', 'Check prose, answer, map, timeline, caption and text twin against one another and cited sources; resolve material conflict through qualified criticism.'],
     ['Given a missing relevant fact, when found, then record learner purpose, source locator and precise insertion target or justified exclusion.', 'Given agreement from own children or copied source chains, when reviewing independence, then it is not counted as separate acceptance.'],
     ['Independent omission and contradiction findings', 'Author response and non-author retest']),
    ('CHIEF-IDENTITY-CUTOVER', 'F-CHIEF-PEER-LOOP', 'R2-034-PEER-RECEIPTS', 'Complete actual Chief identity and knowledge cutover',
     'As the Owner, I want actual Chief Arena and Chief Gravity identities and handover receipts so that names in a document do not masquerade as active sessions.',
     ['Retain retiring Chief contribution or explicit unavailable gaps, KB version, current risks and unfinished work; Owner confirms unique system-suffixed identities.', 'Record actual successor admission, route, capability, received/doing response and role boundaries without switching this assigned branch.'],
     ['Given no successor ACK or no retiring contribution, when cutover is reported, then those items remain pending instead of claiming completed handover.', 'Given two aliases of one context, when two-Chief independence is required, then they cannot satisfy it.'],
     ['Actual identity/admission registry changes', 'Retiring and successor handover receipts']),
    ('PEER-REVIEW-OPERATIONS', 'F-CHIEF-PEER-LOOP', 'R2-034-CHIEF-CADENCE', 'Operate the combined evidence review and escalation loop',
     'As the Owner, I want Chief decisions driven by current evidence and peers so that unattended drift is detected and acted on.',
     ['Use requested30minute combined Chief cadence, actual eligible phase leads, current-byte evidence and traceable decisions; older15minute bootstrap is optional.', 'Preserve standing wait/reminder rules and actual unknown-idle-worker three-attempt escalation; report real sends, replies, elapsed waits and actions separately.'],
     ['Given a timer/log/PID, when reporting progress, then it is not represented as actual AI reasoning or a peer receipt.', 'Given material drift, when detected, then freeze only affected work, notify actual peers and retain the correction/retest trail.'],
     ['Actual review decisions and escalation records', 'Evidence-linked next work and blockers']),
    ('LIVE-OWNER-PILOT', 'F-CHIEF-PEER-LOOP', 'R2-034-LIVE-PILOT', 'Run the actual one-chapter Owner feedback pilot',
     'As the Owner, I want to review real chapter headings in the live app so that my original feedback reaches actual workers and revised outputs.',
     ['Select actual agreed chapter/current bytes; show headings/subheadings,21 existing phase receipts, verdicts/logs and actual original feedback.', 'Run one real feedback-to-worker-to-revised-byte-to-independent-review cycle; retain manual resume URL/commands and do not call the pilot whole-book acceptance.'],
     ['Given a displayed approval, when no real stored decision exists, then the UI cannot manufacture one.', 'Given broken or inaccessible HTML, when pilot is evaluated, then fix and independently retest before calling that slice usable.'],
     ['Actual live pilot trace and Owner decisions', 'Browser/recovery evidence and unresolved findings']),
    ('RUNTIME-TARGET-SAFETY', 'F-SAFE-WORKER-RUNTIME', 'R2-042-SAFE-INVOCATION', 'Verify safe exact-chat worker invocation',
     'As the Owner, I want a small Python-only message sender targeting one existing authorized chat so that automation cannot send arbitrary commands to the wrong window.',
     ['Review exact target identity and arbitrary message parameter, dry-run preview, explicit authorization, bounded action and wrong-window refusal; do not run Windows-only actions from this Linux sandbox.', 'Respect Chief ban on VBS/wscript/cscript, no security bypass, credentials access or broad cross-profile mutation; failure preserves unrelated chats and work.'],
     ['Given an ambiguous/stale window or unsupported platform, when invoked, then fail closed without sending and show a manual fallback.', 'Given injection-like message text, when parameterized, then treat it only as message data and never execute it as shell/code.'],
     ['Reviewed minimal Python interaction contract', 'Actual authorized target/dry-run/send evidence or BLOCKED']),
    ('RUNTIME-SCHEDULER-LIFECYCLE', 'F-SAFE-WORKER-RUNTIME', 'R2-042-SCHEDULER-SAFETY', 'Test scoped scheduler start stop and recovery safely',
     'As the Owner, I want reversible per-worker scheduling so that resuming one task does not enable or redirect every chat.',
     ['Review existing scheduler configuration and backup/rollback before authorized per-target changes; no bulk SQLite enable/update or repeated one-conversation fake slots.', 'Test actual stop, duplicate invocation prevention, crash/restart and manual recovery in approved environment; distinguish scheduled row, process, executed AI task and output.'],
     ['Given a wrong target, duplicate invocation or missing rollback, when scheduling is attempted, then no affected automation starts.', 'Given a scheduled row or heartbeat only, when status is shown, then it is not called worker completion or persistent reasoning.'],
     ['Scoped scheduler lifecycle and rollback evidence', 'Actual invocation/output correlation or blocker']),
    ('RUNTIME-CAPABILITY-PROOF', 'F-SAFE-WORKER-RUNTIME', 'R2-042-FREE-CAPABILITY', 'Verify actual free capabilities and truthful fallback',
     'As the Owner, I want actual cost and child-tool capability checked before use so that a free-looking model label cannot incur unauthorized spend.',
     ['Check actual account route availability and permitted model/tool constraints; preserve reported Cline insufficient-balance and paid-model rejections as failures, not successful children.', 'Separate supported task delegation, distinct model/provider, actual independent reviewer and merely repeated target IDs; parent performs own analysis and reports limits.'],
     ['Given a cost/capability rejection, when it occurs, then stop that route and use actual authorized free/manual fallback without paid retries.', 'Given a claimed child run, when output proof is absent, then mark NOT_RUN/FAILED rather than inferring completion.'],
     ['Capability/cost evidence matrix', 'Actual child receipts and free/manual fallback']),
    ('H20-SUBMISSION-IDENTITY', 'F-H20', 'R2-042-H20-COMPLETE', 'Reconcile H20 submission pointers and governing scope',
     'As the non-author H20 reviewer, I want submission records to name the actual intended bytes and approved boundary so that I can review without selecting a new manuscript myself.',
     ['Reproduce reported missing US-06/US-15 submission paths against actual Legion staging; preserve top-level RESULT_SUBMITTED state and original writer. Chief/author append correct provenance rather than reset/reclaim.', 'Resolve1907versus1915start, section anchors and canonical/staged/served distinction through actual authorized decision; do not select blueprint or grant authorship from this story.'],
     ['Given contradictory descriptive status text, when triaging, then top-level state remains authoritative and narrative discrepancy is corrected with history, not treated as new claim permission.', 'Given no governing scope decision or intended submission bytes, when source review is requested, then affected acceptance remains blocked while read-only reconciliation may continue.'],
     ['Actual Chief/author scope and submission-pointer decisions', 'Current-byte non-author review-ready handoff']),
    ('STUDIO-IDENTITY-ACCESS', 'F-STUDIO-REVIEW', 'R2-045-STABLE-BLOCK-IMPORT', 'Resolve Studio artifact truth and authorized message routing',
     'As an authorized Studio user, I want actual artifact identities and actor-scoped message access so that absent content and another worker mailbox cannot be shown as my accepted output.',
     ['Reconcile reported1858studio-record CLOSED_COMMITTED canonical-path absence against existing draft bytes with actual owner/Chief decision; no false closed badge from stored prose.', 'Replace or adapt reported hardcoded kilo message route only after actual authorized claim; test authenticated actor mapping, unauthorized cross-actor reads, unsafe IDs, absent records and stale hash displays.'],
     ['Given an absent or hash-mismatched artifact, when the surface loads, then it clearly fails closed for acceptance without deleting valid draft/history.', 'Given forged actor/id/path input, when requesting another mailbox or traversing paths, then access is denied without leaking record contents.'],
     ['Record identity reconciliation and historical correction', 'Actor-bound API negative tests and real-browser slice review'])
]


def main(ref):
    register = freeze(ref)
    write(PKG / 'INPUT-REGISTER.json', register)
    contracts = json.loads((ROOT / 'work/design/completion-backlog-042/FEATURE-COMPLETION-CONTRACTS.json').read_text())['features']
    cat_path = ROOT / 'work/backlog/features/catalog.json'
    cat = json.loads(cat_path.read_text())
    features = {f['id']: f for f in cat['features']}
    created = []
    detail = {}
    chapters = []
    cards = []
    recipes = json.loads((ROOT / 'work/design/topic-stories-043/TOPIC-STORY-RECIPES.json').read_text())['recipes']

    def add(suffix, fid, parent, title, user, positive, negative, outputs, deps=(), chapter=None):
        sid = 'R2-046-' + suffix
        d = dict(id=sid, feature_id=fid, parent_story=parent, title=title, user_story=user,
                 inputs=['Current canonical story/claim and exact approved scope', 'Frozen source/manuscript/service identity and existing findings', 'Current independent reviewer reservation and applicable approvals'],
                 entry_criteria=COMMON['entry_criteria'], positive_acceptance=positive, negative_acceptance=negative,
                 required_outputs=outputs, definition_of_done=COMMON['definition_of_done'], continuity=COMMON['continuity'],
                 dependencies=list(deps), reviewer_lane='Actual different qualified source/teaching/technical specialist as affected; Chief reserves identity, no author or own child acceptance',
                 proposed_output_path=f'work/backlog/outputs/{sid}/<actual-claimed-worker>/', chapter_id=chapter)
        description = f'User story: {user}\nFeature: {fid}. Parent/reuse anchor: {parent}.\n'
        for field in ('inputs', 'entry_criteria', 'positive_acceptance', 'negative_acceptance', 'required_outputs', 'definition_of_done', 'continuity'):
            description += '\n' + field.replace('_', ' ').title() + ':\n' + '\n'.join('- ' + s for s in d[field]) + '\n'
        description += '\nReview lane: ' + d['reviewer_lane'] + '\nOutput lane: ' + d['proposed_output_path'] + '\nParent links are not executable completion gates. Reconcile this scoped delta with current equivalent tasks before promotion; no duplicate work or automatic acceptance.\n'
        s = dict(id=sid, title=title, requester='researcher2', description=clean(description), state='PROPOSED', assignee=None,
                 dependencies=list(deps), comments=[], review=None, handover_ack=None, feature_id=fid, parent_story=parent)
        path = STORIES / (sid + '.json')
        if path.exists() and json.loads(path.read_text()) != s:
            raise ValueError('Refusing to overwrite changed existing story ' + sid)
        write(path, s)
        if sid not in features[fid]['stories']:
            features[fid]['stories'].append(sid)
        parts = cat['subtasks'].setdefault(parent, [])
        if sid not in parts:
            parts.append(sid)
        created.append(sid)
        detail[sid] = d
        return sid

    for c in register['chapters']:
        cid = c['chapter_id']
        fid, contract = next((k, v) for k, v in contracts.items() if v.get('chapter_id') == cid)
        parent = contract['completion_story']
        path = c['path']
        context = f"{cid}: {path} at {register['input_revision']}, SHA256 {c['manuscript_sha256']}. This is a Git input snapshot, not accepted scope or served identity."
        gap = add(cid + '-GAP-CLOSURE', fid, parent, f'{cid}: close evidence-led chapter gaps without duplicating existing work',
                  f'As a learner of {cid}, I want the actual chapter coverage, prerequisites and explanations compared with authoritative sources and questions so that omissions are repaired without discarding valid existing work.',
                  [context,
                   'Enumerate every current heading/subheading and missing syllabus/question/prerequisite topic using actual official source and book/edition/page evidence. Record KEEP, REPAIR, OPEN or justified NOT_APPLICABLE for each, including topics absent from the manuscript.',
                   'For every KEEP decision provide actual current-block and source locators; for every relevant omission provide learner purpose, insertion target, precise evidence and uncertainty. Unread book ranges remain UNREAD with resume cursor.',
                   'Reconcile existing chapter baseline, source ledger, approved blueprint, current writers/submissions and043conditional recipe matches. Create only necessary atomic repair/source/visual/testing child proposals with explicit dependencies and different reviewer lane; reuse exact existing work.',
                   'Before actual production, resolve source conflicts, prerequisites and required same-hash blueprint approvals/audit; implement only legitimately claimed authorized deltas. Teach through learner questions, reasoned historical sequence and revision, keeping claims/answers/visual text twins coherent.',
                   'For every discovered required repair retain actual submission, non-author findings, correction/retest and current-byte evidence. Gap closure stays blocked while any relevant essential topic, uncertainty or required review is unresolved.'],
                  ['Given stale/wrong chapter bytes or governing boundary, when work starts, then re-freeze and reconcile before affected writes; never use039cards or heading count as current authority.',
                   'Given a template question or unverified marks label, when coverage is assessed, then treat it as a candidate requiring official validation, not proof of an exam requirement.',
                   'Given no suitable source, approved blueprint or real writer/reviewer, when a gap is found, then report a named blocker/next action rather than fabricate content or claim acceptance.'],
                  [f'{cid} current coverage/reuse/gap matrix with source locators', f'{cid} atomic necessary child proposals or exact reuse mapping', f'{cid} reviewed gap dispositions and current candidate input manifest'], chapter=cid)
        review = add(cid + '-INDEPENDENT-EXIT', fid, parent, f'{cid}: independently inspect the integrated chapter candidate',
                     f'As the reader and Owner of {cid}, I want a different qualified team to test the actual integrated candidate so that authored repairs do not accept themselves.',
                     [context,
                      'Different actual source specialist independently checks factual/chronological/geographic/interpretative claims, missing relevant facts and source lineage against the declared coverage set; unresolved material findings block the affected candidate.',
                      'Different teaching reviewer checks prerequisites, question-led explanation, examples, revision, answers and purposeful visual/text-twin consistency; no forced word/image/answer quota and no repair narration in learner text.',
                      'Actual browser and technical review records candidate/source/served identity, links, DOM structure, mobile/zoom/keyboard behavior, unsafe content checks,21existingphase/verdict/log visibility where surfaced, environment and real outcomes.',
                      'Actual qualified AT and print inspection covers declared chapter scope, reading order, text equivalents, contrast, clipping/page breaks, asset rights and readable learner output. Required unavailable tests remain NOT_RUN/BLOCKED.',
                      'Retest every material repair on current bytes, preserve original findings and exact approval identities. Provide Owner per-heading feedback and explicit authorized chapter exit/handover to the existing parent, separate from whole-book human release.'],
                     ['Given accepted older bytes, when the candidate/source/asset changes materially, then invalidate affected approvals and obtain current-byte retest, not a blanket old PASS.',
                      'Given author/own-child/alias review, file presence, schema PASS or unsupported child consensus, when exit is considered, then do not count it as independent acceptance.',
                      'Given a required open defect or missing human/rights/AT/print evidence, when reporting the chapter, then it stays blocked, never silently waived as not applicable.'],
                     [f'{cid} independent source and teaching findings', f'{cid} actual browser/AT/print/rights run evidence', f'{cid} current-byte defect/retest and Owner chapter-exit packet'], deps=[gap], chapter=cid)
        chapter_cards = []
        for i, t in enumerate(c['topics'], 1):
            key = f'PLAN-046-{cid}-T{i:03d}'
            heading = clean(t['raw_heading'])
            card = dict(id=key, status='CONDITIONAL_PLANNING_CARD_NOT_CANONICAL_CLAIMABLE_STORY', chapter_id=cid, feature_id=fid,
                        planning_parent=gap, canonical_story_id=None, heading=heading, level=t['level'], dom_id=t['dom_id'], occurrence=t['occurrence'],
                        input_revision=c['input_revision'], input_path=path, input_sha256=c['manuscript_sha256'],
                        user_story=f'As a learner studying "{heading}" in {cid}, I want the actual question, facts and prerequisites checked and any necessary delta linked to a real task so that the heading is not mistaken for complete learning coverage.',
                        scope='Evaluate this observed heading occurrence and adjacent prerequisite/omission boundaries, not automatic full drafting. Freeze current stable block ID before dispatch. Merge duplicate/container headings into their actual child scope with reasons.',
                        inputs=[context, 'Actual official syllabus/question references, available source editions/page extracts, approved blueprint and current matching stories'],
                        positive_acceptance=[
                            f'Given occurrence{t["occurrence"]} of "{heading}" at the pinned path, when locating it, then record actual current block/served identity or re-freeze if changed.',
                            'Given actual applicable source and learner question, when comparing current explanation/answers/visuals, then record precise supported KEEP, relevant REPAIR, unresolved OPEN or evidence-justified NOT_APPLICABLE disposition with locators.',
                            'Given a genuine uncovered fact or prerequisite, when triaging it, then record learner purpose, source/edition/page, exact insertion target, scope boundary and uncertainty, including absent neighboring topics.',
                            'Given necessary work, when assigning it, then reuse the current matching canonical task or propose the minimal actual043recipe set with dependency IDs, real review lane and Chief-approved promotion; no automatic story per recipe.',
                            'Given an affected repair, when closing this planning card, then link actual current-byte non-author evidence and required approval/retest or leave the relevant canonical gate blocked.'
                        ],
                        negative_acceptance=[
                            'No heading/file/count, template mark label or unread PDF range proves accepted syllabus or factual completeness.',
                            'No stale input/ambiguous blueprint/current active writer conflict permits direct manuscript edits or duplicate claims.',
                            'Not enough sources/tools/review time means BLOCKED/OPEN, not invented facts, fabricated reviewer receipt or automatic N/A.'
                        ],
                        required_outputs=['Exact heading-to-current-block mapping', 'Evidence/reuse/gap disposition and source resume cursor', 'Actual canonical task/review refs or justified no-new-task decision'],
                        recipe_catalog='work/design/topic-stories-043/TOPIC-STORY-RECIPES.json', recipe_selection='Select only actually needed recipes after comparison;32typesareNOT32tasks/phases.',
                        reviewer_lane='Different qualified source/teaching reviewer reserved through canonical parent work')
            cards.append(card)
            chapter_cards.append(key)
        chapters.append(dict(chapter_id=cid, feature_id=fid, existing_exit_story=parent, new_gap_story=gap,
                             independent_exit_story=review, conditional_topic_cards=chapter_cards,
                             known_heading_count=len(chapter_cards), topic_coverage='OPEN_UNTIL_ACTUAL_SOURCE_COMPARISON; missing topics must be added, not limited to these headings'))

    for suffix, fid, parent, title, user, positive, negative, outputs in CROSS:
        add(suffix, fid, parent, title, user, positive, negative, outputs)

    write(cat_path, cat)
    write(PKG / 'COMMON-STORY-CONTRACT.json', COMMON)
    write(PKG / 'TOPIC-PLANNING-CARDS.json', {'status':'CONDITIONAL_NONCANONICAL_NOT_CLAIMABLE', 'cards':cards})
    write(PKG / 'TRACEABILITY.json', dict(version=1, status='PROPOSED_NOT_EXECUTED_OR_CANONICALLY_SYNCHRONIZED',
          baseline_r2='cc93b019', baseline_factory=register['input_revision'], new_story_ids=created,
          counts=dict(features=len(features), chapters=len(chapters), new_proposals=len(created), conditional_heading_cards=len(cards)),
          chapters=chapters, story_details=detail,
          exclusions=['Unknown missing topics remain explicitly discoverable; no claim of final exhaustive topic list before source comparison.', 'Conditional topic cards are not canonical stories, counts, claims, approvals or new phases.']))
    mapping = []
    for fid, f in features.items():
        new = [s for s in f['stories'] if s in created]
        reuse = [s for s in f['stories'] if s not in created]
        mapping.append(dict(feature_id=fid, title=f['title'], reused_story_ids=reuse, new_story_ids=new,
                            effective_required_story_ids=f['stories'], status='RECONCILE_ALL_OUTCOMES_NOT_BLINDLY_ACCEPT_ALL_CARDS',
                            required_gate='Chief must reconcile equivalent scopes and apply explicit parent completion gates; this map alone cannot enforce canonical acceptance.',
                            evidence_requirements=COMMON['definition_of_done']))
    write(PKG / 'FEATURE-COMPLETION-MAP.json', {'features':mapping, 'final_release_anchor':'R2-042-HUMAN-RELEASE',
          'final_release_rule':'All28actualchapterexits plus actual reviewed assembly, browser/AT, print, rights, corrected/retested defects and authorized human decision. UnitPASS/storycounts/proposalcreationneverrelease.'})
    for ch in chapters:
        cid=ch['chapter_id']
        lines=[f'# {cid}: remaining work and topic-story cards', '', 'All records below are planning, not executed work. Refresh current canonical owner/state and actual source/served identity first.', '',
               '## Linked chapter stories', '', f"- Existing exit: `{ch['existing_exit_story']}`.", f"- Gap closure: `{ch['new_gap_story']}`.", f"- Different-reviewer exit: `{ch['independent_exit_story']}` (depends on gap closure).", '', '## Full chapter contracts', '']
        for sid in (ch['new_gap_story'],ch['independent_exit_story']):
            s=json.loads((STORIES/(sid+'.json')).read_text());lines += ['### '+sid+': '+s['title'],'',s['description'],'']
        lines += ['## Conditional heading-level user stories', '', 'These are not claimable canonical tasks. Compare actual sources first, reuse existing work, instantiate only necessary atomic deltas through the existing pool. Known headings are not a cap on missing-topic discovery.', '']
        for card in [x for x in cards if x['chapter_id']==cid]:
            lines += ['### '+card['id']+': '+card['heading'],'',card['user_story'],'',f"Pinned input: `{card['input_revision']}:{card['input_path']}`; SHA256 `{card['input_sha256']}`; occurrence{card['occurrence']} ({card['level']}).",'', 'Scope: '+card['scope'],'']
            for key in ('positive_acceptance','negative_acceptance','required_outputs'):
                lines += ['#### '+key.replace('_',' ').title(),'']+['- '+x for x in card[key]]+['']
            lines += ['Review: '+card['reviewer_lane']+'. Recipe selection: '+card['recipe_selection'],'']
        p=PKG/'chapters'/f'{cid}.md';p.parent.mkdir(parents=True,exist_ok=True);p.write_text(clean('\n'.join(lines).rstrip()+'\n'))
    lines=['# Remaining cross-cutting user stories R2-046','','14newboundedproposalscomplementexisting042/045outcomes;reviewanddeduplicatebeforepromotion.','']
    for sid in created:
        if detail[sid]['chapter_id'] is None:
            s=json.loads((STORIES/(sid+'.json')).read_text());lines += ['## '+sid+': '+s['title'],'',s['description'],'']
    (PKG/'CROSS-CUTTING-STORIES.md').write_text(clean('\n'.join(lines).rstrip()+'\n'))
    print(json.dumps({'input_revision':register['input_revision'],'new_stories':len(created),'conditional_cards':len(cards),'features':len(features)},indent=2))

if __name__ == '__main__':
    if len(sys.argv)!=2:
        raise SystemExit('usage: build_completion_plan_046.py <pinned-factory-ref>')
    main(sys.argv[1])
