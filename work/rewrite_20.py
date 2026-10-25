#!/usr/bin/env python3
"""Register pass on polity/src/20-inter-state-relations.html.

Every replacement below is exact text from the file; the script fails loudly if
a string is not found, so a silently skipped block cannot slip through.
"""
import sys

P = 'polity/src/20-inter-state-relations.html'

REPL = [
# --- hero -------------------------------------------------------------
('<p>The Union and the states have a referee. The states do not — there is no compulsory forum '
 'for a dispute between two states except the Supreme Court’s original jurisdiction, and even '
 'that only covers “legal rights”. The rest is negotiation, and the negotiators do not always '
 'agree.</p>',
 '<p>The Constitution provides a forum for a dispute between the Union and a state, and for a '
 'dispute between two states only within the original jurisdiction of the Supreme Court. That '
 'jurisdiction is confined to a question on which a legal right of the plaintiff depends. The '
 'remaining differences between states are settled by negotiation, and negotiation does not '
 'always produce a settlement.</p>'),

('<span class="badge green">Mains core</span>',
 '<span class="badge green">Examination relevance</span>'),

# --- 20.0 -------------------------------------------------------------
('<span class="num">20.0</span>Water disputes: Article 262',
 '<span class="num">20.0</span>Water disputes under Article 262'),

('<p>Article 262 has two limbs, and both are traps. <b>262(1)</b> lets Parliament provide for the '
 '<b>adjudication</b> of disputes about the waters of inter-state rivers. <b>262(2)</b> says '
 'Parliament may by law exclude the jurisdiction of <b>all courts, including the Supreme '
 'Court</b>, in respect of such disputes. Parliament used that power in the <b>Inter-State River '
 'Water Disputes Act, 1956</b>.</p>',
 '<p>Article 262 has two limbs. Clause (1) empowers Parliament to provide for the '
 '<b>adjudication</b> of disputes relating to the waters of inter-state rivers. Clause (2) '
 'permits Parliament, by law, to exclude the jurisdiction of <b>all courts, including the '
 'Supreme Court</b>, in respect of such disputes. Parliament exercised that power in the '
 '<b>Inter-State River Water Disputes Act, 1956</b>. Both limbs are examined below, because each '
 'is capable of being stated inaccurately.</p>'),

('<figcaption><b>Figure 20.1</b> — Water disputes take decades because the machinery has no '
 'deadline: the 1956 Act originally set no time limit for an award and no date for a scheme to '
 'be framed. That is the design flaw, not the federal principle.</figcaption>',
 '<figcaption><b>Figure 20.1.</b> The machinery of adjudication created by the Inter-State River '
 'Water Disputes Act, 1956. The Act prescribed no period within which an award was to be given '
 'and no date by which a scheme was to be framed. The delay that followed is attributable to '
 'the statute, and not to the federal principle.</figcaption>'),

# --- 20.1 -------------------------------------------------------------
('<span class="num">20.1</span>Article 131 — the original and exclusive jurisdiction',
 '<span class="num">20.1</span>Original and exclusive jurisdiction under Article 131'),

('<h4>What a state can sue the Union for</h4>',
 '<h4>Claims that lie under Article 131</h4>'),

('<p>Article 131 gives the Supreme Court <b>original and exclusive</b> jurisdiction over a '
 'dispute between the Government of India and one or more states, or between states, where the '
 'dispute involves a <b>question of law or fact on which a legal right</b> of the plaintiff '
 'depends. Two exclusions are well settled: a dispute over the correctness of a <b>treaty or '
 'boundary award</b> (Article 131’s proviso), and a dispute where the state is not asserting a '
 'legal right but a <b>political grievance</b>. The leading cases are <i>State of Karnataka v. '
 'Union of India</i> (1977) and <i>State of Jharkhand v. State of Bihar</i> (2015).</p>',
 '<p>Article 131 confers on the Supreme Court <b>original and exclusive</b> jurisdiction in a '
 'dispute between the Government of India and one or more states, or between two or more '
 'states, where the dispute involves a <b>question of law or fact on which a legal right</b> of '
 'the plaintiff depends. Two exclusions are settled. A dispute concerning the correctness of a '
 '<b>treaty or a boundary award</b> is excluded by the proviso to the article. A dispute in '
 'which the state asserts a <b>political grievance</b> rather than a legal right is not a '
 'dispute under the article at all. The leading authorities are <i>State of Karnataka v. Union '
 'of India</i> (1977) and <i>State of Jharkhand v. State of Bihar</i> (2015).</p>'),

('<td>Water disputes — Parliament may create tribunals and exclude courts</td>',
 '<td>Water disputes: Parliament may constitute tribunals and exclude the courts</td>'),

('<td class="num">132–134</td>', '<td class="num">132 to 134</td>'),

# --- 20.2 -------------------------------------------------------------
('<span class="num">20.2</span>Coordination: councils, zonal and otherwise',
 '<span class="num">20.2</span>Instruments of coordination'),

('<figcaption><b>Figure 20.2</b> — India has never lacked consultative bodies; it lacks bodies '
 'that can <b>decide</b>. The GST Council is the only federal forum whose decision binds both '
 'orders of government, and that is why it is studied as a constitutional innovation.</figcaption>',
 '<figcaption><b>Figure 20.2.</b> The consultative and adjudicatory bodies of the federation. No '
 'such body is wanting in India; what is wanting is a body competent to <b>decide</b>. The GST '
 'Council is the only federal forum whose decision binds both orders of government, and it is on '
 'that account treated as a constitutional innovation.</figcaption>'),

# --- 20.3 -------------------------------------------------------------
('<span class="num">20.3</span>Four disputes in one paragraph each',
 '<span class="num">20.3</span>Four disputes of record'),

('<h5>Ravi–Beas</h5>', '<h5>Ravi-Beas</h5>'),

('<p>Karnataka and Tamil Nadu over the Cauvery, with Kerala and Puducherry as parties. The 1924 '
 'and 1892 agreements were the original basis; the tribunal reported in 2007, the award was '
 'modified by the Supreme Court in <b>2018</b> (with a scheme), and the Cauvery Water Management '
 'Authority was created by executive order.</p>',
 '<p>A dispute between Karnataka and Tamil Nadu, to which Kerala and Puducherry are parties. The '
 'agreements of 1892 and 1924 formed the original basis of the claim. The tribunal reported in '
 '2007. The award was modified by the Supreme Court in <b>2018</b>, a scheme was framed, and the '
 'Cauvery Water Management Authority was constituted by executive order.</p>'),

('<p>Punjab, Haryana and Rajasthan. The tribunal’s 1987 award was never notified in full because '
 'Punjab objected; the Supreme Court in <b>2002</b> struck down Punjab’s 2004 termination law '
 'retrospectively. The dispute is a case study in what happens when an award is not '
 'implemented.</p>',
 '<p>A dispute among Punjab, Haryana and Rajasthan. The award of 1987 has not been notified in '
 'full, Punjab having objected to it. Punjab enacted a law terminating the agreements in '
 '<b>2004</b>; on a reference by the President, the Supreme Court held that law to be '
 'unconstitutional in <b>2016</b>. The dispute illustrates the consequence of an award that is '
 'left unimplemented.</p>'),

('<p>Maharashtra, Karnataka, Andhra Pradesh and Telangana — the tribunal (1969) reported in '
 '2010; Telangana’s bifurcation created a fourth claimant and a new tribunal in 2014. It shows '
 'how <b>reorganisation creates new water disputes</b>.</p>',
 '<p>A dispute among Maharashtra, Karnataka, Andhra Pradesh and Telangana. The tribunal '
 'constituted in 1969 reported in 2010. The bifurcation of Andhra Pradesh added a fourth '
 'claimant, and a further tribunal was constituted in 2014. The dispute shows that '
 '<b>reorganisation may itself create a water dispute</b>.</p>'),

('<p>Goa, Karnataka and Maharashtra over the Mahadayi/Mandovi; Andhra Pradesh and Odisha over the '
 'Vansadhara. Both illustrate the “<b>no tribunal for small rivers</b>” problem and the delay in '
 'constituting tribunals.</p>',
 '<p>Goa, Karnataka and Maharashtra dispute the waters of the Mahadayi, also called the Mandovi. '
 'Andhra Pradesh and Odisha dispute the waters of the Vansadhara. Both illustrate the difficulty '
 'of constituting a tribunal where the river is small, and the delay that precedes '
 'constitution.</p>'),

('<h4>Three facts that decide prelims questions</h4>',
 '<h4>Three propositions of law</h4>'),

('<li>Article 262 is the <b>only</b> provision that allows Parliament to oust the Supreme '
 'Court’s jurisdiction — and it does so only for <b>inter-state river water</b> disputes.</li>',
 '<li>Article 262 is the <b>only</b> provision by which Parliament may exclude the jurisdiction '
 'of the Supreme Court, and it may do so only in respect of <b>disputes concerning the waters of '
 'inter-state rivers</b>.</li>'),

('<li>The <b>Zonal Councils</b> are statutory (States Reorganisation Act, 1956); the '
 '<b>Inter-State Council</b> is constitutional (Article 263) but created by an executive order; '
 'the <b>North Eastern Council</b> is statutory (1971).</li>',
 '<li>The <b>Zonal Councils</b> are statutory, having been created by the States Reorganisation '
 'Act, 1956. The <b>Inter-State Council</b> is provided by Article 263 and was established by '
 'order of the President. The <b>North Eastern Council</b> is statutory, constituted in '
 '1971.</li>'),

('<li>A dispute between a state and the Union about a <b>treaty or boundary award</b> is outside '
 'Article 131 by express proviso.</li>',
 '<li>A dispute between a state and the Union concerning a <b>treaty or a boundary award</b> is '
 'excluded from Article 131 by the proviso to that article.</li>'),

('<h4>Mains one-liner</h4>', '<h4>Note on the scheme</h4>'),

('<p><i>“India has a court for disputes between the Union and the states, a tribunal for '
 'disputes over water, and a council for everything else — and it is precisely the everything '
 'else that keeps testing the federation.”</i></p>',
 '<p>The Constitution therefore provides a court for a dispute between the Union and a state, a '
 'tribunal for a dispute concerning water, and a council of advice for the residue. The residue '
 'is the part of federal practice that is least regulated, and it is there that the working of '
 'the federation is most often tested.</p>'),

('<h2><span class="num">20.4</span>Self-test</h2>', '<h2><span class="num">20.4</span>Questions and answers</h2>'),

('<p>Click to reveal. <button class="iconbtn"', '<p>Select a question to display the answer. <button class="iconbtn"'),

('<div><b>No</b> — it can inquire into and advise on disputes, but it cannot decide them.</div>',
 '<div><b>No</b>. It may inquire into a dispute and advise upon it, but it cannot decide one.</div>'),

('<div><b>Three</b> — a chairman and two members, appointed by the Chief Justice of India from '
 'among Supreme Court and High Court judges.</div>',
 '<div><b>Three</b>: a chairman and two members, appointed by the Chief Justice of India from '
 'among the judges of the Supreme Court and the High Courts.</div>'),

('<div>Disputes between the Union and states, or between states, involving a <b>legal right</b> — '
 'not political grievances, and not treaty or boundary-award questions.</div>',
 '<div>Disputes between the Union and the states, or between two states, in which a <b>legal '
 'right</b> is asserted. Political grievances are outside the article, and so are questions '
 'concerning a treaty or a boundary award.</div>'),
]

src = open(P, encoding='utf-8').read()
missed = [old[:70] for old, _ in REPL if old not in src]
if missed:
    print('NOT FOUND:')
    for m in missed:
        print('  ', m)
    sys.exit(1)
for old, new in REPL:
    src = src.replace(old, new, 1)
open(P, 'w', encoding='utf-8').write(src)
print('applied', len(REPL))
