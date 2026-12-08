"""Build authored teaching bundles and an additive, owner-applied Next binding.
Run from repository root with Python markdown installed. No network calls.
"""
from pathlib import Path
import re, json, html, hashlib
import markdown

ROOT = Path('work/researcher-2/end-to-end')
showcase = Path('work/researcher-2/MASTER-FIVE-SUBJECT-POC-SHOWCASE.md').read_text()
source_register = showcase.split('### Opened sources and provenance')[1].split('### What the showcase')[0]
TOPICS = [
 ('polity','Preamble: wording, commitment and constitutional choice',1,
  [('Was Shah amending the Preamble in this exchange?', 'If we call it a Preamble vote, we misidentify the object. CAD 7.53.24-45 concerns draft Article 1. Use the precise location before inferring a constitutional choice.'),
   ('Does absence of a word prove absence of a value?', 'No. Compare substantive provisions and the arguments. Ambedkar invoked Directive Principles while resisting a fixed economic organization; do not infer rejection of all social-policy commitments.'),
   ('Can the later phrase be reconstructed from memory?', 'Use the constitutional footnote. Democratic Republic remains; Socialist and Secular were added. If a memory conflicts with the text, repair the memory, not the quotation.')],
  ['Objectives Resolution: popular authority','Draft Article 1: competing arguments','Later Preamble wording: textual change'],
  'The three stages are related historical evidence, not a claim that the 1948 proposal enacted the later wording.',
  [('A student says Democratic was removed when Socialist was inserted. Repair the claim using the wording comparison.', 'The amended phrase retains Democratic Republic. Identify the earlier and amended phrases rather than treating the adjectives as substitutes.'),('Why is rejection of Shah\'s wording insufficient to prove rejection of secular commitments?', 'The proposal concerned draft Article 1; disagreement can concern expression and location. Examine substantive provisions and arguments before inferring the absence of a value.')]),
 ('history','1857 in Central India: actors, territory and aftermath',2,
  [('Is modern MP a single political actor in 1857?', 'No. If the regional heading makes the learner imagine one government, separate princely territories, British administration and military groups. Jhansi is not in present-day MP.'),
   ('Can the ruler stand for every soldier at Gwalior?', 'No. The opened account distinguishes Sindhia\'s position from support among soldiers. Track actor and institution separately instead of assigning one territorial allegiance.'),
   ('Does a proclamation establish implementation?', 'No. If a promise is being used as proof of equality, ask for operative rules and outcomes. The formal transfer to Crown rule did not transfer sovereignty to the population.')],
  ['Different actors and political territories','Connected resistance across 1857-1859','1858 transfer and promises: test implementation'],
  'This is a selected relationship sequence, not a verified marching route or a claim of unified rebel command.',
  [('Why can Gwalior not simply be labelled loyal or rebellious?', 'The ruler and some soldiers took different positions. Specify whose conduct the source supports.'),('A proclamation promises fair public-service access. What additional evidence would establish implementation?', 'Recruitment rules, access arrangements and observed appointments/outcomes. A promise alone establishes stated policy, not achieved equality.')]),
 ('economy','Inflation: distinguish price level, rate and transmission',3,
  [('Does inflation falling from 8% to 4% mean prices fell?', 'No. If both rates are positive, the level can rise more slowly. Recompute the fixed-basket example before moving to policy.'),
   ('Must WPI and CPI move together?', 'No. Coverage, weights and price stages differ. If they diverge, inspect the series and components rather than declaring an error.'),
   ('Can a repo rise guarantee an immediate fall in food prices?', 'No. Trace funding, contracts and spending; then distinguish a supply constraint. If the shock is a crop failure, interest rates do not directly create output.'),
   ('Can this reference certify today\'s corridor?', 'No. Its discussion of proposed SDF is dated. Teach transaction directions but defer current rates and operating-corridor certification until dated RBI evidence is checked.')],
  ['Policy and funding conditions','Bank contracts and borrower spending','Price pressure over time: supply also matters'],
  'Arrows mean can influence, conditional on contracts, balance sheets and supply conditions. They do not promise equal or instant pass-through.',
  [('A fixed basket costs 1000, then 1080, then 1123.20. Calculate the successive inflation rates and interpret them.', '8%, then 4%. Prices rose in both intervals; the rate of increase slowed.'),('Why might a floating-rate borrower and fixed-rate borrower respond differently to a policy change?', 'Contractual benchmarks and reset terms differ. Policy changes do not mechanically rewrite every contract at once.')]),
 ('geography','MP relief and drainage: Malwa, Narmada, Son and Satpura',4,
  [('Does Narmada-Son mean one continuous river?', 'No. If a structural/regional label is mistaken for a hydrological link, trace the outlets: Narmada westward; Son joins Ganga. A grouping is not a tributary relationship.'),
   ('Can a north-south section show westward flow by a left-right downhill arrow?', 'Not honestly. A section shows relative elevation along its stated axis. Use a separate plan-view relationship for the along-valley direction.'),
   ('Does plateau membership prove identical village conditions?', 'No. Local slope, soils and drainage vary. If asked about a site, obtain site evidence instead of substituting the regional label.')],
  ['Relief: plateau, valley and highland differ','Narmada westward; Son to Ganga','Satpura south of Narmada: relative position'],
  'Relationship schematic, not a map, surveyed profile or claim of a continuous uniform Narmada-Son graben.',
  [('Repair: Son is a tributary of the Yamuna because it lies in the larger Ganga system.', 'The Son joins the Ganga. Membership in a larger basin does not make every river a tributary of every other branch.'),('Why can a state boundary not determine flood routes?', 'Drainage follows relief and connected channels. Political and drainage boundaries are different classifications.')]),
 ('language','Administrative voice: preserve agency, modality and conditions',5,
  [('Can may become will in a passive transformation?', 'No. If the transformation promises what was only possible/permitted, it changes institutional meaning even if the syntax looks fluent.'),
   ('Can an unknown passive actor be invented?', 'No. If the source says the application was approved, retain the unknown actor or seek context; do not manufacture the Collector as approver.'),
   ('Can every sentence be made passive by moving an object?', 'No. The officer arrived has no direct object for this ordinary transformation. Diagnose the clause structure before applying a pattern.'),
   ('What must a precis preserve here?', 'Keep the deadline, residence condition, discretionary clarification and lack of guaranteed selection. If compression removes these, repair meaning before counting words.')],
  ['Actor + modal + action + object + condition','Change grammatical focus, not commitment','Check modality, agency, timing and eligibility'],
  'The subject can change while the actor, permission/obligation and conditions remain intact. No arrow authorizes an invented fact.',
  [('Transform: The authority may approve eligible claims after verification.', 'Eligible claims may be approved by the authority after verification. May, eligibility and verification are preserved.'),('Why is Applications close on 30 June not equivalent to Residents will be selected by 30 June?', 'The latter invents selection, changes an application deadline into a decision deadline and suppresses conditions.')])
]
ROOT.mkdir(parents=True,exist_ok=True)
rows={}
for slug,title,number,questions,nodes,twin,activities in TOPICS:
    d=ROOT/'topics'/slug;d.mkdir(parents=True,exist_ok=True)
    lesson=re.split(r'^## '+str(number)+r'\. ',showcase,flags=re.M)[1]
    lesson=re.split(r'^## \d+\. ',lesson,flags=re.M)[0]
    lesson='# '+lesson
    # Replace planning-only visual specifications with the actually implemented figure.
    lesson=re.sub(r'^### Visual .*?(?=^### |\Z)','',lesson,flags=re.M|re.S)
    lesson+='\n\n## Source ledger and boundaries\n'+source_register
    plan=f'# {title}: topic decisions\n\nThis is an executed content slice, not a claim that the whole chapter is complete.\n\n'
    for q,a in questions: plan+=f'### {q}\n\n{a}\n\n'
    plan+='Proceed with these supported relationships now. Independent review and any current-policy/geological extensions remain open; they do not block this bounded lesson.\n'
    blueprint=f'# Teaching blueprint: {title}\n\nStart with the first misconception in the decisions file; let its answer determine which distinction needs explaining. Read the sourced lesson, compare the relationship figure with its text twin, then close the lesson and attempt retrieval. Feedback diagnoses meaning, not a fixed score threshold.\n\n'
    blueprint+='The implemented SVG is a static relationship model with real text, title, description and a text equivalent. Its arrows are labelled sequence or reasoning links, not unverified physical routes or guaranteed causal effects.\n\n'+twin+'\n\n'
    blueprint+='Content correctness checks: '+ '; '.join(q for q,a in questions)+ '\n\nNo generated historical scene is needed to resolve this relationship. No forced state fact is added to Language or Economy. The MP relation is used only where geography or historical boundaries require it.\n'
    retrieval='# Retrieve before checking\n\nClose the lesson. Explain the relationship, not only the label. These are authored practice tasks, not attributed exam questions.\n\n'
    for i,(q,a) in enumerate(activities,1):retrieval+=f'## Task {i}\n\n{q}\n\n### Feedback after attempting\n\n{a}\n\n'
    retrieval+='If the response repeats the diagnosed misconception, revisit the precise passage and try a new example. If the relationship is correct but evidence is missing, revisit the source locator. No learner attempt or successful transfer has been observed yet.\n'
    for name,text in [('plan.md',plan),('blueprint.md',blueprint),('lesson.md',lesson),('retrieval.md',retrieval)]: (d/name).write_text(text.rstrip()+"\n")
    svg=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 450" role="img" aria-labelledby="title-{slug} desc-{slug}"><title id="title-{slug}">{html.escape(title)}</title><desc id="desc-{slug}">{html.escape(twin)}</desc><defs><marker id="arrow-{slug}" markerWidth="10" markerHeight="10" refX="8" refY="3" orient="auto"><path d="M0,0 L0,6 L9,3 z" fill="#183c52"/></marker></defs>'
    for i,label in enumerate(nodes):
        y=20+i*145
        svg+=f'<rect x="30" y="{y}" width="840" height="85" rx="10" fill="#eef5f8" stroke="#183c52"/><text x="55" y="{y+48}" fill="#142f42" font-family="sans-serif" font-size="22">{i+1}. {html.escape(label)}</text>'
        if i<2:svg+=f'<path d="M450,{y+88} L450,{y+140}" stroke="#183c52" stroke-width="2" marker-end="url(#arrow-{slug})"/><text x="470" y="{y+119}" font-family="sans-serif" font-size="16">next distinction</text>'
    svg+='</svg>'
    if (d/'custom.svg').exists(): svg=(d/'custom.svg').read_text()
    (d/'relationship.svg').write_text(svg)
    body='<p class="notice">Researcher 2 teaching POC. Source limits and review gaps are explicit. This is not an approved course.</p>'
    body+='<nav aria-label="Lesson sections"><a href="#decisions">Decisions</a> | <a href="#lesson">Lesson</a> | <a href="#practice">Retrieval</a></nav>'
    body+='<section id="decisions">'+markdown.markdown(plan,extensions=['tables'])+'</section>'
    body+='<section id="lesson">'+markdown.markdown(lesson,extensions=['tables'])+'</section>'
    body+='<figure>'+svg+'<figcaption>'+html.escape(twin)+'</figcaption></figure>'
    body+='<section id="practice"><h2>Try before revealing feedback</h2>'
    for i,(q,a) in enumerate(activities,1):body+=f'<article><h3>Task {i}</h3><p>{html.escape(q)}</p><details><summary>Reveal reasoning after attempting task {i}</summary><p>{html.escape(a)}</p></details></article>'
    body+='</section><section>'+markdown.markdown(blueprint)+'</section>'
    rows[slug]={'title':title,'html':body,'route':'/researcher-2/'+slug}
(ROOT/'binding').mkdir(exist_ok=True)
(ROOT/'binding'/'lessons.json').write_text(json.dumps(rows,indent=2)+'\n')
(ROOT/'manifest.json').write_text(json.dumps({k:{'title':v['title'],'route':v['route'],'subject_slug_in_existing_app':'english' if k=='language' else k} for k,v in rows.items()},indent=2)+'\n')
print('Built',len(rows),'topic packages with plan, blueprint, sourced lesson, retrieval and SVG.')
