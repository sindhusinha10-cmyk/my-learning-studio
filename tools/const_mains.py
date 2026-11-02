"""Twelve model answers for the Mains Answer Lab, and the diagram each one carries.

Every answer here is written for this book, to the word band the paper sets: a ten
mark answer inside 150 words and a fifteen mark answer inside 250, counted by the
build and printed under each facsimile page. No official paper is in this tree, so
an answer is a model of the form and not a reproduction of a commission key (D-51).

Each entry carries the question as it is set, the answer as paragraphs, and the
three labels of the hand drawn diagram that sits in its margin. The diagram is
drawn by `tools/build_question_papers.py` from those labels, so the picture and the
answer cannot drift apart.
"""

BAND = {10: (120, 160), 15: (200, 260)}

ANSWERS = [
    {
        'qid': 'M-01', 'track': 'UPSC', 'home': '10', 'marks': 15,
        'question': 'The doctrine of the basic structure has no textual basis in the '
                    'Constitution. Examine.',
        'body': [
            'Article 368 confers on Parliament the power to amend the Constitution by way of '
            'addition, variation or repeal, and it names no limit on the substance of the '
            'amendment. The doctrine of the basic structure, stated in Kesavananda Bharati in 1973, '
            'therefore rests on inference and not on a clause: the power to amend is a power to '
            'amend a Constitution, and a power that destroys the identity of the document it '
            'amends has exceeded itself.',
            'The objection is textual and serious. A court that reads a limit into an unlimited '
            'clause is doing what Article 13 forbids to a legislature, and the identity of a '
            'structure is not a list. The answer the court gave is that the limit is not a list but '
            'a test, and that the test has been applied sparingly: free and fair elections, '
            'judicial review, the separation of powers, federalism, secularism, and the dignity of '
            'the individual.',
            'The doctrine is best defended on consequence rather than on text. Its four uses, from '
            'Indira Nehru Gandhi in 1975 to the electoral bonds judgment of 2024, all concerned a '
            'law that sought to remove the institution that could review it. A Constitution whose '
            'amending body can lawfully abolish judicial review has not amended the Constitution; '
            'it has ended it.'],
        'sketch': ('Article 368', ['the amending power', 'a test, not a list', 'the review that '
                                   'survives']),
    },
    {
        'qid': 'M-02', 'track': 'UPSC', 'home': '11', 'marks': 15,
        'question': 'Why did the Constituent Assembly choose parliamentary government in place of '
                    'a presidential system?',
        'body': [
            'The Assembly chose the parliamentary model for three reasons that it stated on the '
            'floor. The first was experience: the Government of India Act, 1919 and the Act of 1935 '
            'had given the provinces responsible government, and the Assembly inherited a working '
            'cabinet system with a treasury bench, an opposition and a confidence rule. A '
            'presidential system would have been written from the beginning, in the sixth year of a '
            'war that had shown what a constitution costs to replace.',
            'The second was accountability in a House elected on a wide electorate after 1950. '
            'Article 75 makes the Council of Ministers responsible to the House of the People, and '
            'the question hour, the cut motion and the no confidence motion all depend on a '
            'government that must keep a majority on the floor rather than hold a fixed term in '
            'the calendar.',
            'The third was the fear of a divided executive in a country of many parties and many '
            'languages. A President elected directly would be a second centre of legitimacy, and '
            'the Assembly, which had watched a Governor answer to London, chose one visible head of '
            'government and one ceremonial head of state under Article 53 read with Article 74. A '
            'model that has held for seventy five years is itself the argument for it.'],
        'sketch': ('the Act of 1935', ['responsible government', 'Article 75 confidence',
                                       'one executive']),
    },
    {
        'qid': 'M-03', 'track': 'UPSC', 'home': '14', 'marks': 10,
        'question': 'Examine the discretion of the Governor under Article 200 in the light of the '
                    'judgments of the Supreme Court.',
        'body': [
            'Article 200 gives the Governor four courses on a bill passed by a State legislature: '
            'assent, withholding assent, reservation for the consideration of the President, and, '
            'where the bill is not a money bill, return it to the House with a message. The words '
            'of the article confer a discretion, and the judgments have narrowed it.',
            'The first narrowing is procedural. A Governor is not a court of appeal on policy, and '
            'the advice of the Council of Ministers under Article 163 binds in the ordinary case. '
            'The discretion survives only in the classes the courts have accepted: a bill that '
            'endangers the position of the High Court, a bill against the Constitution or a '
            'directive principle, and a bill of grave national importance.',
            'The second narrowing is temporal. A bill cannot be held indefinitely, and the '
            'practice of keeping a bill without decision is not the exercise of a discretion but '
            'the refusal of one.'],
        'sketch': ('Article 200', ['assent, withheld or reserved', 'the accepted classes',
                                   'Article 201 decides']),
    },
    {
        'qid': 'M-04', 'track': 'MPPSC', 'home': '13', 'marks': 15,
        'question': 'The anti-defection law has strengthened party discipline at the cost of '
                    'parliamentary accountability. Discuss.',
        'body': [
            'The Tenth Schedule, inserted by the Fifty-second Amendment in 1985, disqualifies a '
            'member who voluntarily gives up the membership of the party on whose ticket the member '
            'was elected, and a member who votes against a direction of the party. Its purpose was '
            'stated: to stop the politics of defection that had toppled governments in the 1960s '
            'and 1970s, and to make a mandate mean something for the life of a House.',
            'The cost is visible in the same House. A member who must vote with the party has less '
            'reason to attend the debate, and a government that holds a majority has no need to '
            'persuade. The committee system, which is where a member without office does the work '
            'of scrutiny, now carries the scrutiny the floor no longer carries.',
            'The balance the court has struck is procedural: Kihoto Hollohan made the decision of '
            'the Speaker subject to judicial review, and the later cases have required a decision '
            'within a reasonable time. A reform that is discussed, and not yet law, is to hand the '
            'decision to the President or the Governor acting on the advice of the Election '
            'Commission, and to confine the disqualification to a vote on a confidence motion or a '
            'money bill.'],
        'sketch': ('Tenth Schedule', ['the whip', 'scrutiny moves to committees',
                                      'review of the Speaker']),
    },
    {
        'qid': 'M-05', 'track': 'UPSC', 'home': '08b', 'marks': 10,
        'question': 'Explain the significance of Justice K. S. Puttaswamy v. Union of India (2017) '
                    'for the right to privacy.',
        'body': [
            'A nine judge bench held that privacy is a fundamental right under Article 21, '
            'overruling the two earlier decisions of 1954 and 1962 that had denied it. The right is '
            'not absolute: a restriction must be by law, must pursue a legitimate aim, and must be '
            'proportionate, which the court stated as a three fold test and applied to Aadhaar in '
            '2018.',
            'The significance is in three places. It is a right that had been denied for sixty '
            'three years, and it is now the ground of the data protection statute of 2023. It is a '
            'method, because proportionality is now the test for every restriction on a right and '
            'not only on privacy. And it is a limit, because a state that collects information '
            'about a citizen must show why, and a purpose that is not legitimate is not saved by '
            'consent in a form nobody reads.'],
        'sketch': ('Article 21', ['privacy', 'the three tests', 'Aadhaar 2018']),
    },
    {
        'qid': 'M-06', 'track': 'UPSC', 'home': '25', 'marks': 15,
        'question': 'The tribunals created under Articles 323A and 323B were meant to relieve the '
                    'courts. Examine how far they have done so, and what the Supreme Court has '
                    'required of them.',
        'body': [
            'Article 323A allows Parliament alone to create an administrative tribunal for service '
            'matters, and Article 323B allows Parliament and a State legislature to create '
            'tribunals for the matters it lists, among them taxation, land reforms and elections. '
            'The purpose was stated in the amendment of 1976 and repeated in 1985: a service '
            'dispute that takes ten years in a High Court should take one year in a tribunal.',
            'The record is mixed. The tribunals have reduced the arrears in service matters, and '
            'they have also accumulated arrears of their own, because a tribunal headed by a '
            'retired judge and staffed by borrowed officers is only as fast as its vacancies allow. '
            'The Madras Bar Association cases of 2010 and 2021 found that the executive had kept '
            'the appointment and the removal of tribunal members, and struck down the rules that '
            'allowed it.',
            'The requirement of the court is now fourfold: the qualification of a member is fixed '
            'by the statute, the appointment is by a committee the judiciary shares, the tenure is '
            'secure, and the tribunal does not displace the jurisdiction of a High Court under '
            'Article 226 where the High Court is the guardian of a right. Rojer Mathew in 2019 '
            'applied the four and struck down the rules of 2017.'],
        'sketch': ('Article 323A', ['the service tribunal', 'the appointment committee',
                                    'Article 226 survives']),
    },
    {
        'qid': 'M-07', 'track': 'MPPSC', 'home': '19', 'marks': 10,
        'question': 'Discuss the role of the Finance Commission in Indian fiscal federalism.',
        'body': [
            'Article 280 requires a Finance Commission every fifth year to recommend the '
            'distribution of the taxes shared under Article 270 between the Union and the States, '
            'the principles of the grants in aid under Article 275, and any other matter the '
            'President refers. Its award is accepted as a matter of convention, and its '
            'recommendations on the vertical share and the horizontal formula decide the money a '
            'State has.',
            'The fifteenth commission raised the share of the States to forty one per cent of the '
            'divisible pool, and the formula it used weighs income distance, population, area and '
            'forest cover, which is a judgement about need and not a calculation. A State that is '
            'poor and forested, as Madhya Pradesh is, gains from the weights, and a State that is '
            'rich loses, which is the redistribution the article was written for.'],
        'sketch': ('Article 280', ['the vertical share', 'the horizontal formula',
                                   'grants in aid']),
    },
    {
        'qid': 'M-08', 'track': 'MPPSC', 'home': '21', 'marks': 15,
        'question': 'Evaluate the effect of the Seventy-third Amendment on the representation of '
                    'women in the panchayats of Madhya Pradesh.',
        'body': [
            'Article 243D requires that not less than one third of the total number of seats in a '
            'panchayat at every level be reserved for women, and that the offices of chairperson be '
            'reserved in the manner the State legislature provides. Madhya Pradesh was the first '
            'State to raise the reservation to fifty per cent, by an amendment of 2006 to its '
            'Panchayat Raj Adhiniyam of 1993.',
            'The effect is measured in numbers and in tenure. Women hold about half of the seats in '
            'the three tiers, the Janpad and Zila Panchayats included, and a body that was male in '
            'composition in 1990 is not one today. The criticism that the reservation produces '
            'proxy members, whose husbands attend, is made less often than it was, and it is '
            'answered by the second term: a woman who is elected twice has the experience a proxy '
            'does not.',
            'The limits are the limits of the whole amendment. A panchayat that has no untied funds '
            'and no function of its own has little for a member to do, and the State Finance '
            'Commission under Article 243I is the body that decides whether the seat carries money. '
            'Representation without resources is a seat without power, and the two must be read '
            'together.'],
        'sketch': ('Article 243D', ['one third, raised to half', 'a second term',
                                    'Article 243I money']),
    },
    {
        'qid': 'M-09', 'track': 'UPSC', 'home': '18', 'marks': 15,
        'question': 'Article 356 was rewritten by its own use. Examine the statement with reference '
                    'to the judgments and the practice since 1994.',
        'body': [
            'Article 356 allows the President, on receipt of a report from the Governor or '
            'otherwise, to assume the functions of a State government if satisfied that the '
            'government cannot be carried on in accordance with the Constitution. Between 1950 and '
            '1994 it was used more than a hundred times, and in most of those cases the '
            'satisfaction was the satisfaction of the Union government and not a finding about the '
            'State.',
            'S. R. Bommai in 1994 changed the practice in three steps: a proclamation is subject to '
            'judicial review, the floor of the House is the only test of majority, and the Assembly '
            'may not be dissolved before Parliament has considered the proclamation. Rameshwar '
            'Prasad in 2006 applied the third and restored an Assembly that had been dissolved to '
            'prevent a government from being formed at all.',
            'The practice since 1994 is the evidence of the change. The number of proclamations has '
            'fallen sharply, and where one is made, as in Manipur in February 2025, the Assembly is '
            'suspended rather than dissolved, the statutory resolution is taken in Parliament '
            'within two months, and the record names the report that justified it. The article '
            'reads the same; it is now read by a court, and the reading is the rewrite.'],
        'sketch': ('Article 356', ['the satisfaction', 'Bommai review', 'the floor test']),
    },
    {
        'qid': 'M-10', 'track': 'UPSC', 'home': '09', 'marks': 15,
        'question': 'Article 44 directs a uniform civil code. Should the direction be given effect '
                    'to, and on what terms?',
        'body': [
            'Article 44 places the uniform civil code among the directive principles that are not '
            'enforceable in a court. The difficulty is not the desirability of one law of marriage '
            'and succession but the history of personal law: it was left to the communities in '
            '1950, and the Shah Bano judgment of 1985 and the Act of 1986 that answered it made any '
            'reform of Muslim personal law look like an interference with a minority.',
            'The case for the direction is equality. A woman whose right to maintenance depends on '
            'the community she was born in is not equal before the law, and Article 44 is the only '
            'clause that names the remedy. The case against a code imposed at once is that it would '
            'confirm the fear the history created, and that a law of succession is not a coat that '
            'fits every family.',
            'The terms a candidate should argue are three. Reform by consent, through the '
            'codification of each personal law on the principles the Constitution already requires. '
            'A floor of rights that no personal law may fall below, which the courts can enforce '
            'without a code. And a uniform law of marriage and succession that applies to those who '
            'choose it, with the option left open, so that the direction is met by degrees and not '
            'by a decree.'],
        'sketch': ('Article 44', ['personal law', 'Shah Bano 1985', 'a floor of rights']),
    },
    {
        'qid': 'M-11', 'track': 'MPPSC', 'home': '10', 'marks': 10,
        'question': 'Explain the holding in I. R. Coelho v. State of Tamil Nadu (2007) on the Ninth '
                    'Schedule.',
        'body': [
            'Article 31B protects a law placed in the Ninth Schedule from a challenge under Part '
            'III, and the protection was absolute in its terms. In I. R. Coelho a nine judge bench '
            'held that a law placed in the Schedule after 24 April 1973, the date of Kesavananda, '
            'may be tested against the basic structure, and that a right in Part III which forms '
            'part of that structure cannot be taken away by an entry in a Schedule.',
            'The reasoning is that Article 31B is itself subject to Article 368, and an amendment '
            'that removes judicial review of a law is an amendment that damages the structure. The '
            'judgment keeps the protection for the entries made before 1973, which is the date on '
            'which the doctrine was stated, and it applies the test case by case to the entries '
            'made after it.'],
        'sketch': ('Article 31B', ['the Ninth Schedule', '24 April 1973',
                                   'the basic structure test']),
    },
    {
        'qid': 'M-12', 'track': 'UPSC', 'home': '26', 'marks': 10,
        'question': 'The electoral bonds judgment of 2024 rests on the right to information. '
                    'Discuss.',
        'body': [
            'A five judge bench struck down the scheme on 15 February 2024 because a donation made '
            'through a bond the donor does not have to name denies the voter the information that '
            'Article 19(1)(a) protects. The court applied the proportionality test of Puttaswamy '
            'and held that the State had not shown that an anonymous donation was necessary for '
            'the legitimate aim of curbing black money.',
            'The reasoning has three steps: the information about who funds a party is information '
            'about the working of the constitutional system, the scheme made that information '
            'unavailable even to the Commission, and a restriction on the right must be the least '
            'restrictive means. The court ordered the State Bank to stop issuing bonds and to '
            'disclose the record, and the disclosure that followed is the material a paper can '
            'cite.'],
        'sketch': ('Article 19(1)(a)', ['the anonymous donation', 'proportionality',
                                        'disclosure ordered']),
    },
]
