/**
 * checkPlainEnglish.js
 *
 * One place that turns an internal check id into words an Owner can read.
 *
 * Every entry was read from the code that emits the id, at the file and line
 * given in `defined_at`. An entry that the code does not support is not written
 * here. A code that reaches this module without an entry gets an honest
 * fallback that says the meaning is not established, instead of a sentence I
 * invented.
 *
 * Shape of one entry:
 *   label      short name, a few words
 *   means      what the check looks at, in plain English
 *   you_do     what the Owner must decide, or null when the Owner decides nothing
 *   agent_only true when an agent can clear it without the Owner, which is what
 *              lets the screen hide the raw id behind "technical checks"
 *   defined_at file and line where the id is emitted
 *
 * Zero U+2013 and zero U+2014 in this file.
 */

const STEP1 = 'mppsc new nov/step1/validator_guard.py';
const STEP1_SERVICE = 'mppsc new nov/step1/service.py';
const STEP2 = 'mppsc new nov/step2/service.py';
const STEP2_CHECKS = 'mppsc new nov/step0/subject_reports.py';
const STEP3 = 'mppsc new nov/step3/checkers/run_all.py';
const STEP4 = 'mppsc new nov/step4/assemble.py';
const STEP5 = 'mppsc new nov/step5/acceptance_gate.py';

export const CHECK_CODES = {
  // ---------------------------------------------------------------- Step 1 story and coverage gates
  'G-STORY-1': {
    label: 'Story labels',
    means: 'Every story segment says where it comes from: a real source, a mix, or an invented frame. An invented frame must carry a note that explains it.',
    you_do: null,
    agent_only: true,
    defined_at: STEP1 + ':224',
  },
  'G-STORY-2': {
    label: 'Invented frames are listed',
    means: 'Every invented or mixed story segment is also listed, with its note, under the heading Fictional segments in the coverage file.',
    you_do: null,
    agent_only: true,
    defined_at: STEP1 + ':271',
  },
  'G-COV-1': {
    label: 'Topic coverage floor',
    means: 'The coverage percentage counts only rows that are marked covered, come from a real source and carry evidence. It must reach 90.0 percent. The stored totals must also agree with a fresh recount of the rows.',
    you_do: 'Decide whether to add a source book for the topics that have no chapter, or to accept the gap as it stands.',
    agent_only: false,
    defined_at: STEP1 + ':393',
  },
  'G-COV-2': {
    label: 'Coverage credit is earned',
    means: 'A row may count as coverage only when its status is covered, its source is real and its evidence is not empty. Invented text never counts.',
    you_do: null,
    agent_only: true,
    defined_at: STEP1 + ':313',
  },
  'G-COV-3': {
    label: 'One row per syllabus unit',
    means: 'Every coverage row carries one of the three allowed statuses, and each syllabus unit appears exactly once.',
    you_do: null,
    agent_only: true,
    defined_at: STEP1 + ':313',
  },
  'G-COV-4': {
    label: 'Real claims carry a source',
    means: 'A story segment marked real, or a coverage row marked real, must point at a real book and sheet range.',
    you_do: null,
    agent_only: true,
    defined_at: STEP1 + ':431',
  },

  // ---------------------------------------------------------------- Step 1 C1 checklist
  'C1-01': {
    label: 'Source identity',
    means: 'Each mapped source has its id, file name, byte count, SHA-256 and repository path.',
    you_do: null,
    agent_only: true,
    defined_at: STEP1_SERVICE + ' checklist build, ids also listed in Step1View.jsx:23',
  },
  'C1-02': {
    label: 'Edition recorded',
    means: 'The edition or version of each source was observed on the title page or in the metadata, not assumed.',
    you_do: null,
    agent_only: true,
    defined_at: STEP1_SERVICE + ' checklist build',
  },
  'C1-03': {
    label: 'Region was readable',
    means: 'The extraction method and a rendered page sample show that the pages could actually be read.',
    you_do: null,
    agent_only: true,
    defined_at: STEP1_SERVICE + ' checklist build',
  },
  'C1-04': {
    label: 'Page and sheet are separate',
    means: 'Printed page and PDF sheet are recorded as two observed values for every mapped region.',
    you_do: null,
    agent_only: true,
    defined_at: STEP1_SERVICE + ' checklist build',
  },
  'C1-05': {
    label: 'Chapter regions complete',
    means: 'Every region of the assigned chapter is named with a state: mapped, partial, blocked or not run.',
    you_do: null,
    agent_only: true,
    defined_at: STEP1_SERVICE + ' checklist build',
  },
  'C1-06': {
    label: 'Source topics and gaps kept apart',
    means: 'Each topic says whether it came from a source or is a gap candidate.',
    you_do: null,
    agent_only: true,
    defined_at: STEP1_SERVICE + ' checklist build',
  },
  'C1-07': {
    label: 'Blockers classified',
    means: 'A blocked source is labelled with its cause, such as encrypted, corpus missing or OCR pending, and with the path or the attempt that proves it.',
    you_do: 'A source that needs an authorized copy is your decision, because an agent cannot obtain the copy.',
    agent_only: false,
    defined_at: STEP1_SERVICE + ' checklist build',
  },
  'C1-08': {
    label: 'Unread pages disclosed',
    means: 'Pages that were not read are named with the reason instead of being left out quietly.',
    you_do: 'Decide whether an unread region may stay unread before the contents list is accepted.',
    agent_only: false,
    defined_at: STEP1_SERVICE + ' checklist build',
  },
  'C1-09': {
    label: 'Chapter agrees with the plan',
    means: 'The chapter and the candidate topic list agree, or a written proposal explains the difference.',
    you_do: null,
    agent_only: true,
    defined_at: STEP1_SERVICE + ' checklist build',
  },
  'C1-10': {
    label: 'Old references resolve',
    means: 'Legacy references join to real files, and any missing file is named.',
    you_do: null,
    agent_only: true,
    defined_at: STEP1_SERVICE + ' checklist build',
  },
  'C1-11': {
    label: 'Later steps held',
    means: 'Step 2 and Step 3 carry their held markers while Step 1 waits for the Owner.',
    you_do: null,
    agent_only: true,
    defined_at: STEP1_SERVICE + ' checklist build',
  },
  'C1-12': {
    label: 'No invented facts, no dashes',
    means: 'The authored text holds no en dash and no em dash, and every claim traces to a named page range.',
    you_do: null,
    agent_only: true,
    defined_at: STEP1_SERVICE + ' checklist build',
  },
  'p0_blockers': {
    label: 'Encrypted books',
    means: 'Books that are encrypted and need an authorized copy before their pages can be read.',
    you_do: 'Provide an authorized copy, or accept that the book stays out of the contents list.',
    agent_only: false,
    defined_at: STEP1_SERVICE + ':1537',
  },
  'duplicate_node_ids': {
    label: 'Duplicate topic ids',
    means: 'Two topics carry the same id in the merged contents list.',
    you_do: null,
    agent_only: true,
    defined_at: STEP1_SERVICE + ':1528',
  },
  'gap_coverage': {
    label: 'Gap share',
    means: 'The share of topics with no source is above the allowed limit, so the contents list is not ready for the Owner gate.',
    you_do: 'Decide whether to add a source for the gap topics or to accept them as listed gaps.',
    agent_only: false,
    defined_at: STEP1_SERVICE + ':1552',
  },
  'PENDING_M4_REVIEW': {
    label: 'Waiting for your acceptance',
    means: 'The contents list is built and not yet accepted. Only you or Kilo can accept it in the screen.',
    you_do: 'Read the plan and, when it is right, press Accept. No agent may press it for you.',
    agent_only: false,
    defined_at: 'runtime/step1/<subject>/state.json acceptance_status',
  },
  'ACCEPTED_M4': {
    label: 'Accepted by the Owner',
    means: 'The Owner accepted this contents list revision, and Step 2 may start.',
    you_do: null,
    agent_only: false,
    defined_at: 'runtime/step1/<subject>/state.json acceptance_status',
  },

  // ---------------------------------------------------------------- Step 2 criteria
  'C2-01': {
    label: 'Every claim has an id',
    means: 'Each extracted claim carries a stable id.',
    you_do: null,
    agent_only: true,
    defined_at: STEP2 + ':125',
  },
  'C2-02': {
    label: 'Every claim has a locator',
    means: 'Each claim points at a source id plus a printed page or a sheet.',
    you_do: null,
    agent_only: true,
    defined_at: STEP2 + ':126',
  },
  'C2-03': {
    label: 'Passage was read',
    means: 'The cited passage carries a verbatim span and its hash, not only a search snippet.',
    you_do: null,
    agent_only: true,
    defined_at: STEP2 + ':127',
  },
  'C2-04': {
    label: 'Numbers and names exact',
    means: 'Numbers, dates, names and territorial terms were compared against the opened source.',
    you_do: null,
    agent_only: true,
    defined_at: STEP2 + ':128',
  },
  'C2-05': {
    label: 'Limits kept',
    means: 'Negation, qualification and uncertainty are kept in the claim text.',
    you_do: null,
    agent_only: true,
    defined_at: STEP2 + ':129',
  },
  'C2-06': {
    label: 'OCR claims labelled',
    means: 'A claim taken from machine-read text says which OCR slice it came from and whether it was checked.',
    you_do: null,
    agent_only: true,
    defined_at: STEP2 + ':130',
  },
  'C2-07': {
    label: 'Conflicts kept',
    means: 'When two sources disagree, both readings are kept instead of being smoothed into one.',
    you_do: null,
    agent_only: true,
    defined_at: STEP2 + ':131',
  },
  'C2-08': {
    label: 'Scope matched',
    means: 'What was covered matches the approved blueprint, and the gaps and exclusions are listed.',
    you_do: null,
    agent_only: true,
    defined_at: STEP2 + ':132',
  },
  'C2-09': {
    label: 'Fact and inference apart',
    means: 'An observed statement is kept apart from an inferred one.',
    you_do: null,
    agent_only: true,
    defined_at: STEP2 + ':133',
  },
  'C2-10': {
    label: 'Step 3 held',
    means: 'Step 2 output says Step 3 is held, so writing cannot start early.',
    you_do: null,
    agent_only: true,
    defined_at: STEP2 + ':134',
  },
  'C2-11': {
    label: 'Producer is not acceptor',
    means: 'The independent acceptance stays pending until a reviewer who did not write the text signs it.',
    you_do: 'You or a reviewer signs. The producing agent must never sign its own work.',
    agent_only: false,
    defined_at: STEP2 + ':135',
  },
  'C2-12': {
    label: 'Result is revision bound',
    means: 'The output carries an evidence hash and the revision of Step 1 it was built from.',
    you_do: null,
    agent_only: true,
    defined_at: STEP2 + ':136',
  },

  // ---------------------------------------------------------------- Step 2 checks
  'STEP1_NOT_ACCEPTED': {
    label: 'Step 1 is not accepted yet',
    means: 'Step 2 refuses to start because the contents list for this subject has no Owner acceptance.',
    you_do: 'Accept the contents list in Step 1 when it is right. Until then Step 2 stays closed.',
    agent_only: false,
    defined_at: STEP2 + ':571',
  },
  'our_data_present': {
    label: 'Step 2 files exist',
    means: 'At least one Step 2 our_data.json file exists for this subject.',
    you_do: null,
    agent_only: true,
    defined_at: STEP2_CHECKS + ':601',
  },
  'our_data_schema': {
    label: 'Step 2 file shape',
    means: 'The Step 2 file carries its schema version, book id, claims, omissions, nodes and counts.',
    you_do: null,
    agent_only: true,
    defined_at: STEP2_CHECKS + ':628',
  },
  'claims_present': {
    label: 'Claims exist',
    means: 'Every Step 2 subject file carries at least one claim.',
    you_do: null,
    agent_only: true,
    defined_at: STEP2_CHECKS + ':633',
  },
  'citations_resolve': {
    label: 'Citations valid',
    means: 'Every claim has a printed page of at least one, and a sheet range that does not run backwards.',
    you_do: null,
    agent_only: true,
    defined_at: STEP2_CHECKS + ':636',
  },
  'no_unresolved_conflicts': {
    label: 'Conflicts closed',
    means: 'No source conflict is left marked unresolved.',
    you_do: null,
    agent_only: true,
    defined_at: STEP2_CHECKS + ':639',
  },
  'passages_linked': {
    label: 'Passages placed on a topic',
    means: 'At least 90.0 percent of claims carry a topic id from the accepted contents list, and no unplaced block is silent: it must carry a reason.',
    you_do: 'Decide whether unplaced front matter or appendix text may stay unplaced for this subject.',
    agent_only: false,
    defined_at: STEP2_CHECKS + ':662',
  },
  'claims_complete': {
    label: 'Claim fields complete',
    means: 'Every claim has its claim id, block id and topic id.',
    you_do: null,
    agent_only: true,
    defined_at: STEP2 + ':1245',
  },
  'source_locators': {
    label: 'Claim locators present',
    means: 'Every claim has a printed page or a sheet start.',
    you_do: null,
    agent_only: true,
    defined_at: STEP2 + ':1263',
  },
  'verbatim_spans': {
    label: 'Verbatim text kept',
    means: 'Every claim carries the exact source text and its hash.',
    you_do: null,
    agent_only: true,
    defined_at: STEP2 + ':1280',
  },
  'conflicts_preserved': {
    label: 'Conflicts recorded',
    means: 'Source conflicts are recorded with both readings.',
    you_do: null,
    agent_only: true,
    defined_at: STEP2 + ':1295',
  },
  'omissions_documented': {
    label: 'Omissions written down',
    means: 'What was left out of this book is written down.',
    you_do: null,
    agent_only: true,
    defined_at: STEP2 + ':1304',
  },
  'step3_held': {
    label: 'Step 3 held',
    means: 'The book file says Step 3 is held.',
    you_do: null,
    agent_only: true,
    defined_at: STEP2 + ':1311',
  },
  'independent_acceptance': {
    label: 'Reviewer pending',
    means: 'A reviewer who did not produce the text has not signed yet, and the file says so.',
    you_do: 'A reviewer signs. The producer must not.',
    agent_only: false,
    defined_at: STEP2 + ':1320',
  },
  'revision_bound': {
    label: 'Bound to a revision',
    means: 'The output carries its evidence hash and the Step 1 revision it came from.',
    you_do: null,
    agent_only: true,
    defined_at: STEP2 + ':1331',
  },

  // ---------------------------------------------------------------- Step 3 checkers
  'current_facts': {
    label: 'Current facts',
    means: 'Facts that change with time were checked against a current source.',
    you_do: null,
    agent_only: true,
    defined_at: STEP3 + ':21',
  },
  'data_fact_checker': {
    label: 'Data and facts',
    means: 'Numbers, names and dates in the chapter agree with the source material.',
    you_do: null,
    agent_only: true,
    defined_at: STEP3 + ':22',
  },
  'all_books_coverage': {
    label: 'All books covered',
    means: 'Every book assigned to this subject appears in the chapters.',
    you_do: null,
    agent_only: true,
    defined_at: STEP3 + ':23',
  },
  'current_affairs_subtopic_coverage': {
    label: 'Current affairs topics',
    means: 'Current affairs subtopics assigned to this subject appear in the chapters.',
    you_do: null,
    agent_only: true,
    defined_at: STEP3 + ':24',
  },
  'storytelling_teaching_style': {
    label: 'Story style',
    means: 'The chapter tells the subject as a story and teaches it, as the Owner asked.',
    you_do: null,
    agent_only: true,
    defined_at: STEP3 + ':25',
  },
  'svg_image_validation': {
    label: 'Diagrams valid',
    means: 'Every diagram is a valid drawing and carries its source.',
    you_do: null,
    agent_only: true,
    defined_at: STEP3 + ':26',
  },
  'technical_zero_dash_print': {
    label: 'Print and dashes',
    means: 'No en dash or em dash is present, and the page is ready to print and to read with a screen reader.',
    you_do: null,
    agent_only: true,
    defined_at: STEP3 + ':27',
  },
  'mp_coverage': {
    label: 'Madhya Pradesh coverage',
    means: 'The chapters carry the Madhya Pradesh part of the syllabus.',
    you_do: 'Decide whether to add a Madhya Pradesh source book when this check fails for a lack of material.',
    agent_only: false,
    defined_at: STEP3 + ':28',
  },
  'missing_facts': {
    label: 'Missing facts',
    means: 'Facts the source book holds but the chapter leaves out were listed.',
    you_do: null,
    agent_only: true,
    defined_at: STEP3 + ':29',
  },
  'section_10': {
    label: 'Section 10',
    means: 'The chapter follows the section 10 writing rules.',
    you_do: null,
    agent_only: true,
    defined_at: STEP3 + ':30',
  },
  'image_provenance': {
    label: 'Image source',
    means: 'Every image says where it came from.',
    you_do: null,
    agent_only: true,
    defined_at: STEP3 + ':31',
  },
  'pillar1': {
    label: 'Pillar 1: data and facts',
    means: 'The first of the six validation pillars: data and facts.',
    you_do: null,
    agent_only: true,
    defined_at: 'mppsc new nov/frontend/src/components/StepGateBar.jsx:24',
  },
  'pillar2': {
    label: 'Pillar 2: book coverage',
    means: 'The second pillar: every assigned book is used.',
    you_do: null,
    agent_only: true,
    defined_at: 'mppsc new nov/frontend/src/components/StepGateBar.jsx:25',
  },
  'pillar3': {
    label: 'Pillar 3: current affairs',
    means: 'The third pillar: current affairs and subtopics.',
    you_do: null,
    agent_only: true,
    defined_at: 'mppsc new nov/frontend/src/components/StepGateBar.jsx:26',
  },
  'pillar4': {
    label: 'Pillar 4: story and style',
    means: 'The fourth pillar: storytelling and teaching style.',
    you_do: null,
    agent_only: true,
    defined_at: 'mppsc new nov/frontend/src/components/StepGateBar.jsx:27',
  },
  'pillar5': {
    label: 'Pillar 5: diagrams',
    means: 'The fifth pillar: diagrams and images.',
    you_do: null,
    agent_only: true,
    defined_at: 'mppsc new nov/frontend/src/components/StepGateBar.jsx:28',
  },
  'pillar6': {
    label: 'Pillar 6: print and dashes',
    means: 'The sixth pillar: technical rules, zero dashes and print.',
    you_do: null,
    agent_only: true,
    defined_at: 'mppsc new nov/frontend/src/components/StepGateBar.jsx:29',
  },

  // ---------------------------------------------------------------- Step 4 assembly checks
  'input_dir_exists': {
    label: 'Chapter folder exists',
    means: 'The folder that holds this subject chapters exists.',
    you_do: null,
    agent_only: true,
    defined_at: STEP4 + ':154',
  },
  'chapters_exist': {
    label: 'Chapters exist',
    means: 'At least one chapter page exists for this subject.',
    you_do: null,
    agent_only: true,
    defined_at: STEP4 + ':162',
  },
  'output_exists': {
    label: 'Book file exists',
    means: 'The assembled book page exists.',
    you_do: null,
    agent_only: true,
    defined_at: STEP4 + ':172',
  },
  'html_doctype': {
    label: 'Page type declared',
    means: 'The book page declares itself as an HTML page.',
    you_do: null,
    agent_only: true,
    defined_at: STEP4 + ':181',
  },
  'html_title': {
    label: 'Book title present',
    means: 'The book page has a title element with text in it.',
    you_do: null,
    agent_only: true,
    defined_at: STEP4 + ':191',
  },
  'html_body': {
    label: 'Body present',
    means: 'The book page has a body element.',
    you_do: null,
    agent_only: true,
    defined_at: STEP4 + ':203',
  },
  'toc_present': {
    label: 'Contents list present',
    means: 'The book page carries its table of contents.',
    you_do: null,
    agent_only: true,
    defined_at: STEP4 + ':211',
  },
  'chapters_in_book': {
    label: 'Chapters in the book',
    means: 'The book page holds at least one chapter section.',
    you_do: null,
    agent_only: true,
    defined_at: STEP4 + ':219',
  },
  'forbidden_dashes': {
    label: 'No long dashes',
    means: 'No en dash and no em dash appear in the generated book.',
    you_do: null,
    agent_only: true,
    defined_at: STEP4 + ':227',
  },
  'svg_validity': {
    label: 'Diagrams valid',
    means: 'Every diagram in the book is well formed.',
    you_do: null,
    agent_only: true,
    defined_at: STEP4 + ':235',
  },
  'broken_links': {
    label: 'No dead links',
    means: 'No link points at an empty target.',
    you_do: null,
    agent_only: true,
    defined_at: STEP4 + ':248',
  },
  'pdf_proof': {
    label: 'Print proof',
    means: 'A PDF proof of the book was rendered so the print shape can be checked.',
    you_do: null,
    agent_only: true,
    defined_at: 'mppsc new nov/step4/pdf_proof.py:190',
  },

  // ---------------------------------------------------------------- Step 5 release gate
  'BOOK_MISSING': {
    label: 'Book is missing',
    means: 'The assembled book page does not exist, so the release cannot be judged.',
    you_do: null,
    agent_only: true,
    defined_at: STEP5 + ':643',
  },
  'NO_SECTIONS': {
    label: 'No chapters in the book',
    means: 'The assembled book page holds no chapter section.',
    you_do: null,
    agent_only: true,
    defined_at: STEP5 + ':657',
  },
  'FORBIDDEN_DASHES': {
    label: 'Long dashes in the book',
    means: 'The assembled book holds an en dash or an em dash.',
    you_do: null,
    agent_only: true,
    defined_at: STEP5 + ':660',
  },
  'EMPTY_ANCHOR': {
    label: 'Dead links in the book',
    means: 'A link in the book points at an empty target.',
    you_do: null,
    agent_only: true,
    defined_at: STEP5 + ':663',
  },
  'SVG_WITHOUT_TEXT_TWIN': {
    label: 'Diagram without words',
    means: 'A diagram has no hidden text twin, so a screen reader cannot describe it.',
    you_do: null,
    agent_only: true,
    defined_at: STEP5 + ':666',
  },
  'NO_TITLE': {
    label: 'Book has no title',
    means: 'The assembled book has no title element.',
    you_do: null,
    agent_only: true,
    defined_at: STEP5 + ':670',
  },
  'PDF_MISSING': {
    label: 'Print proof missing',
    means: 'The PDF proof of the book does not exist.',
    you_do: null,
    agent_only: true,
    defined_at: STEP5 + ':728',
  },
  'PRIOR_STEP_NOT_PASSING': {
    label: 'An earlier step is failing',
    means: 'One of Steps 0 to 4 does not carry a passing validation and testing report for this subject, and the release gate cannot skip it.',
    you_do: null,
    agent_only: true,
    defined_at: STEP5 + ':689',
  },
  'OWNER_SIGNOFF_MISSING': {
    label: 'Your sign off is missing',
    means: 'No Owner signature is bound to this exact book revision.',
    you_do: 'Read the book and sign it yourself. No agent signs for you.',
    agent_only: false,
    defined_at: STEP5 + ':689',
  },
  'OWNER_HASH_MISMATCH': {
    label: 'Signature is for another version',
    means: 'A signature exists but it was made for a different revision of the book.',
    you_do: 'Sign the current revision again.',
    agent_only: false,
    defined_at: STEP5 + ':689',
  },
  'ACCEPTED': {
    label: 'Released',
    means: 'Every gate passed and the Owner signed this exact revision.',
    you_do: null,
    agent_only: false,
    defined_at: STEP5 + ':34',
  },
  'HELD_STEP3': {
    label: 'Held at Step 3',
    means: 'The release is held because Step 3 output is not passing.',
    you_do: null,
    agent_only: true,
    defined_at: STEP5 + ':35',
  },
  'REJECTED': {
    label: 'Rejected',
    means: 'The release gate found a defect that must be fixed before a release.',
    you_do: null,
    agent_only: true,
    defined_at: STEP5 + ':36',
  },
};

// Report and record status words that the screens print.
export const STATUS_WORDS = {
  PASSED: 'Passed',
  FAILED: 'Failed',
  BLOCKED: 'Blocked, needs a decision',
  NOT_RUN: 'Not run yet',
  PENDING: 'Pending',
  LOCKED: 'Locked until the earlier step passes',
  MISSING: 'Not run yet',
  READY: 'Waiting for its reports',
  NOT_TRACKED: 'Not tracked',
};

const FALLBACK_LABEL = 'Unnamed check';

/**
 * The plain entry for an id, with an honest fallback.
 *
 * The fallback never guesses a meaning. It says the meaning is not established
 * and keeps the id, so the gap is visible instead of covered by a sentence.
 */
export function plainCheck(id, definedAt) {
  const key = String(id || '').trim();
  const hit = CHECK_CODES[key];
  if (hit) return { id: key, ...hit };
  return {
    id: key,
    label: FALLBACK_LABEL,
    means:
      'The meaning of this check is not established. The id is not in the plain words list, so no sentence is claimed for it. (id defined at ' +
      (definedAt || 'an unrecorded place') +
      ')',
    you_do: null,
    agent_only: true,
    defined_at: definedAt || null,
  };
}

/** True when the id is one an agent can clear without the Owner. */
export function isAgentOnly(id) {
  const hit = CHECK_CODES[String(id || '').trim()];
  return hit ? hit.agent_only !== false : true;
}

/** The label for an id, or the id itself when no entry exists. */
export function checkLabel(id) {
  const hit = CHECK_CODES[String(id || '').trim()];
  return hit ? hit.label : String(id || FALLBACK_LABEL);
}

/** The small technical line, for the detail area behind "Show technical checks". */
export function technicalLine(id) {
  return 'technical: ' + String(id || 'unknown');
}

/** A plain status word for a report or record status. */
export function statusWord(status) {
  const key = String(status || '').trim().toUpperCase();
  return STATUS_WORDS[key] || (key ? key.charAt(0) + key.slice(1).toLowerCase() : 'Unknown');
}
