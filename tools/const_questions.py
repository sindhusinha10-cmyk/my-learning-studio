"""The question bank: authored items, in the pattern of the official papers.

Every item here is written for this book. No official paper of the UPSC, the MPPSC
or any other State commission is in this tree, and the shelf list that names one is
a finding list that may not be cited, so an item cannot claim to be a previous-year
question. Each row says what it is: an item authored to the pattern of the track it
sits in, with the key reasoned here and the chapter of this book that teaches it.
The key column of the bank prints that fact on every row, and the ledger station
counts the items with no official source as a defect of the shelf and not of the
item. That reading is D-51 in polity/work/IMPLEMENTOR-PRE-FLIGHT-DOUBTS.md.

Fields, in order:

    id       P-M-001 for a Madhya Pradesh item, P-U-001 for a UPSC item,
             P-S-001 for another State commission
    track    MPPSC, UPSC or STATE
    home     the chapter of this book that answers it
    stem     the question
    options  four options, in the order they are printed
    key      1 to 4
    solution why the key is right, in two or three clauses
    trap     the option most often chosen, and why it is wrong
"""

ITEMS = [
    ('P-M-001', 'MPPSC', '21', 'Which Article of the Constitution provides for the constitution of '
     'a State Finance Commission, and how often is it constituted?',
     ('Article 243G, once in five years', 'Article 243I, once in five years',
      'Article 243K, once in five years', 'Article 280, once in five years'), 2,
     'Article 243I requires the Governor to constitute a Finance Commission every fifth year to '
     'review the finances of the panchayats and recommend the principles of the grants in aid '
     'from the State.',
     'Option 1 is chosen because 243G reads like the finance article; it is the article on the '
     'powers of the panchayats and the devolution by the legislature.'),
    ('P-M-002', 'MPPSC', '21', 'The Madhya Pradesh Panchayat Raj Adhiniyam of 1993 provides for '
     'which of the following at the district level?',
     ('A District Planning Committee under Article 243ZD only',
      'A Janpad Panchayat and a Zila Panchayat as the middle and the top tier',
      'A Metropolitan Planning Committee under Article 243ZE',
      'A State Election Commission under Article 243K'), 2,
     'The Act creates the three tiers the Constitution permits, and in Madhya Pradesh the middle '
     'tier is the Janpad Panchayat and the district tier the Zila Panchayat.',
     'Option 1 is the confusion between the district planning body of Article 243ZD and the '
     'district panchayat, which are two different bodies with two different compositions.'),
    ('P-M-003', 'MPPSC', '22', 'Which of the following is true of the Fifth Schedule areas in '
     'Madhya Pradesh?',
     ('The Governor may declare an area a Scheduled Area and may alter its boundaries',
      'Parliament alone may declare a Scheduled Area',
      'The President may declare an area a Scheduled Area, and the Governor administers it',
      'The Supreme Court may declare an area a Scheduled Area on a petition'), 3,
     'Paragraph 6 of the Fifth Schedule gives the President the power to declare, alter or rescind '
     'a Scheduled Area, and paragraph 5 gives the Governor the power to administer it and to make '
     'regulations.',
     'Option 1 is chosen because the Governor administers the area and even reports on it; the '
     'power to declare it is the President\'s, on consultation with the Governor.'),
    ('P-M-004', 'MPPSC', '12', 'The Electoral College for the election of the President of India '
     'does not include which of the following?',
     ('Elected members of the Legislative Assemblies of the States',
      'Elected members of the Legislative Assemblies of the Union territories with legislatures',
      'Nominated members of the House of the People',
      'Elected members of the Council of States'), 3,
     'Article 54 confines the college to the elected members of both Houses of Parliament and of '
     'the Legislative Assemblies of the States and of the Union territories that have '
     'legislatures, so a nominated member is outside it.',
     'Option 4 is the oldest trap in the chapter: the Council of States is a House of Parliament '
     'and its elected members vote, while its nominated members do not.'),
    ('P-M-005', 'MPPSC', '13', 'A money bill may be introduced in the Madhya Pradesh Legislative '
     'Assembly only',
     ('on the recommendation of the Governor and in the Assembly, not the Council',
      'in either House, on the recommendation of the Governor',
      'in the Council, with the prior approval of the Assembly',
      'in the Assembly, without any recommendation of the Governor'), 1,
     'Article 207 read with Article 199 applies the Union rule to the States: a money bill needs '
     'the Governor\'s recommendation and may be introduced only in the Assembly, and the Council '
     'has fourteen days to make recommendations the Assembly may reject.',
     'Option 4 is chosen because a bill of the State is introduced in the Assembly in either '
     'case; the recommendation of the Governor is what makes it a money bill.'),
    ('P-M-006', 'MPPSC', '22', 'The special responsibility of the Governor of Madhya Pradesh for '
     'the administration of the Scheduled Areas of the State flows from',
     ('Article 371', 'Article 371A', 'paragraph 5 of the Fifth Schedule', 'Article 244'), 3,
     'Paragraph 5 of the Fifth Schedule gives the Governor of a State having Scheduled Areas the '
     'special responsibility for their administration and the power to make regulations for them, '
     'and Article 244 is the article that introduces the Schedule.',
     'Option 1 is chosen because Article 371 is the article on special provision for a State; '
     'Article 371 as it stands names Maharashtra and Gujarat, and the letters after it name other '
     'States, none of them Madhya Pradesh.'),
    ('P-M-007', 'MPPSC', '17', 'Which of the following does not lie to the High Court under '
     'Article 226?',
     ('Habeas corpus against an order of preventive detention passed under a State law',
      'Mandamus against a panchayat that refuses to hold an election it is bound to hold',
      'Quo warranto against the Advocate General of the State',
      'Certiorari against a judgment of the Supreme Court of India'), 4,
     'Article 226 reaches every person and authority within the territory of the State, and the '
     'Supreme Court is not such an authority: a judgment of the Supreme Court is corrected by a '
     'review under Article 137 or by a curative petition, and not by a writ from a High Court.',
     'Option 3 is chosen because the Advocate General is appointed by the Governor and not by the '
     'court; quo warranto lies against a public office of a substantive character, and the office '
     'of the Advocate General is one.'),
    ('P-M-008', 'MPPSC', '23', 'The Madhya Pradesh Public Service Commission is constituted under '
     'which Article, and what is the tenure of a member?',
     ('Article 315, and six years or until the age of 62, whichever is earlier',
      'Article 315, and six years or until the age of 65, whichever is earlier',
      'Article 316, and five years or until the age of 62, whichever is earlier',
      'Article 320, and five years or until the age of 60, whichever is earlier'), 1,
     'Article 315 requires a Public Service Commission for the Union and for each State, and '
     'Article 316 fixes the tenure of a member at six years or until the age of 62 in the case of '
     'a State commission.',
     'Option 4 is chosen because Article 320 governs the functions of the commission; the tenure '
     'is in Article 316, and the age for a member of a State commission is 62.'),
    ('P-M-009', 'MPPSC', '19', 'Which of the following taxes is levied and collected by the Union '
     'but assigned in whole to the States?',
     ('The tax on the sale of goods in the course of inter-State trade under Article 269',
      'The tax on income under Article 270',
      'The surcharge on income tax under Article 271',
      'The tax on the sale of goods within a State under Article 286'), 1,
     'Article 269 names the taxes the Union levies and collects and assigns wholly to the States, '
     'among them the tax on inter-State sales; the taxes under Article 270 are shared on the '
     'recommendation of the Finance Commission and the surcharge under 271 is not shared at all.',
     'Option 2 is chosen because income tax is the largest Union tax; it is shared, and shared is '
     'not assigned.'),
    ('P-M-010', 'MPPSC', '16', 'The Supreme Court has held that the power of judicial review is '
     'part of the basic structure in which case, and what did it strike down?',
     ('Kesavananda Bharati, and the whole of Article 368',
      'Minerva Mills, and the clause that made a directive principle immune from challenge',
      'Golak Nath, and the Twenty-fourth Amendment',
      'Indira Nehru Gandhi, and Article 329A'), 2,
     'Minerva Mills in 1980 held that judicial review and the balance between Part III and Part IV '
     'are parts of the basic structure and struck down section 4 of the Forty-second Amendment, '
     'which had put a law giving effect to Articles 39(b) and 39(c) beyond challenge.',
     'Option 4 is close: Article 329A was struck down in Indira Nehru Gandhi, on free and fair '
     'elections, and the item asks for the judicial review holding of Minerva Mills.'),
    ('P-M-011', 'MPPSC', '26', 'Under the Representation of the People Act, 1951, the period '
     'within which an election petition must be presented is',
     ('forty five days from the date of the declaration of the result',
      'thirty days from the date of the declaration of the result',
      'sixty days from the date of the notification of the election',
      'ninety days from the date of the declaration of the result'), 1,
     'Section 80 read with section 81 of the Act of 1951 requires the petition to be presented '
     'within forty five days from the date of the declaration of the result, to the High Court '
     'having jurisdiction.',
     'Option 2 is the period within which an appeal or a review is filed in ordinary civil '
     'practice, and the Act is not the Code of Civil Procedure here.'),
    ('P-M-012', 'MPPSC', '9', 'A law giving effect to the directive principles in Article 39(b) '
     'and 39(c) may be protected from a challenge under Articles 14 and 19 by which Article?',
     ('Article 31A', 'Article 31B', 'Article 31C', 'Article 37'), 3,
     'Article 31C, inserted by the Twenty-fifth Amendment in 1971, protects such a law, and the '
     'protection was upheld in Kesavananda as far as the first part of the article goes.',
     'Option 2 is chosen because 31B protects a law in the Ninth Schedule; that is a protection by '
     'entry in a Schedule and not by the article on directive principles.'),
    ('P-U-001', 'UPSC', '8', 'Which of the following is not a restriction permitted on the freedom '
     'of speech and expression by Article 19(2) as it stands today?',
     ('The security of the State', 'Public order',
      'The friendly relations with foreign States', 'The reputation of a public officer'), 4,
     'Article 19(2) names sovereignty and integrity, security of the State, friendly relations '
     'with foreign States, public order, decency and morality, contempt of court, defamation and '
     'incitement to an offence; the reputation of a public officer is not a ground in itself.',
     'Option 3 is chosen because friendly relations and foreign States seem political rather than '
     'legal; the ground was added by the First Amendment in 1951.'),
    ('P-U-002', 'UPSC', '10', 'Consider the following statements about Article 368 and the basic '
     'structure. 1. An amendment that damages the basic structure is void. 2. The doctrine was '
     'stated for the first time in Golak Nath. Which is correct?',
     ('1 only', '2 only', 'Both 1 and 2', 'Neither 1 nor 2'), 1,
     'The doctrine of the basic structure was stated in Kesavananda Bharati in 1973; Golak Nath in '
     '1967 held only that a fundamental right could not be amended, which is a different and '
     'narrower proposition.',
     'Option 3 is chosen by readers who take Golak Nath as the first limit on the amending power, '
     'which it is, and the doctrine of a structure that survives amendment, which it is not.'),
    ('P-U-003', 'UPSC', '15', 'The writ of quo warranto differs from the other constitutional '
     'writs in that',
     ('it is available only against a judicial officer',
      'it does not seek to quash an order but to question the holding of an office',
      'it is issued only by the Supreme Court', 'it lies only where a fundamental right is '
      'violated'), 2,
     'Quo warranto calls on a person holding a public office of a substantive character to show '
     'the authority by which the office is held, and it does not reach an order passed by the '
     'office.',
     'Option 4 is chosen because the writs of Article 32 are collected under fundamental rights; '
     'each writ has its own object and quo warranto is about the office, not about a right.'),
    ('P-U-004', 'UPSC', '18', 'Which of the following is true of a proclamation of financial '
     'emergency under Article 360?',
     ('It has been proclaimed once, in 1991', 'It may be revoked by the President only on a '
      'resolution of the House of the People',
      'It has never been proclaimed', 'It may be proclaimed only during a national emergency'), 3,
     'No proclamation under Article 360 has ever been issued; the two occasions on which it was '
     'considered, in 1991 and in 2020, did not lead to a proclamation.',
     'Option 1 is chosen because 1991 is the year of the balance of payments crisis, in which a '
     'proclamation was prepared and not issued.'),
    ('P-U-005', 'UPSC', '11', 'The pleasure doctrine in Article 310 is',
     ('absolute, and Article 311 is only a procedural direction',
      'subject to Article 311, which requires an inquiry before a dismissal',
      'inapplicable to a member of an All India Service',
      'a rule of the Union alone, and not of the States'), 2,
     'Article 310 holds office during the pleasure of the President or Governor, and Article 311 '
     'reads the pleasure down by requiring an inquiry and a reasonable opportunity in the cases '
     'it names.',
     'Option 1 is chosen because 310 is unqualified in its own words; the qualification is in the '
     'next article and in the doctrine of Tulsiram Patel.'),
    ('P-U-006', 'UPSC', '24', 'Which of the following is not a statutory body?',
     ('The National Human Rights Commission', 'The Central Vigilance Commission',
      'The Reserve Bank of India', 'The Comptroller and Auditor General'), 4,
     'The Comptroller and Auditor General is a constitutional office under Article 148, created '
     'by the Constitution itself; the other three are created by an Act of Parliament, the '
     'Protection of Human Rights Act of 1993, the CVC Act of 2003 and the Reserve Bank of India '
     'Act of 1934.',
     'Option 3 is chosen because the Reserve Bank is older than independence; it is a company '
     'incorporated by a statute of 1934 and taken over by the State in 1949, and an old statute '
     'is still a statute.'),
    ('P-U-007', 'UPSC', '20', 'The Governor of a State may reserve a bill for the consideration '
     'of the President under Article 200 when',
     ('the bill is a money bill in every case',
      'the bill derogates from the powers of the High Court, or is against the Constitution, or '
      'in the opinion of the Governor is opposed to a directive principle',
      'the bill has been rejected once by the Council', 'the bill is a bill of the State List '
      'only'), 2,
     'Article 200 read with Article 201 gives the Governor a discretion to reserve a bill, and the '
     'cases the courts have accepted are the bill that endangers the position of the High Court, '
     'the bill against the Constitution or a directive principle, and a bill of grave national '
     'importance.',
     'Option 4 is chosen because a State List bill is the ordinary kind; the reservation is an '
     'exception to the ordinary assent and not a rule of subject matter.'),
    ('P-U-008', 'UPSC', '14', 'Which of the following powers does the Council of Ministers of a '
     'State not exercise?',
     ('The framing of rules for the transaction of the business of the government',
      'The removal of a judge of the High Court of the State',
      'The appointment of the Advocate General of the State',
      'The preparation of the annual budget of the State'), 2,
     'A judge of a High Court is removed by the President on an address of Parliament under '
     'Article 218 read with Article 124, and no State government takes part in it.',
     'Option 3 is chosen because the Advocate General is appointed by the Governor, which is to '
     'say on the advice of the Council; the removal of a judge is removed from that advice '
     'altogether.'),
    ('P-U-009', 'UPSC', '25', 'The appellate tribunal under Article 323A is',
     ('a tribunal for service matters, which may be created by Parliament alone',
      'a tribunal for revenue matters, which a State may create',
      'a tribunal for election matters, which the Supreme Court supervises',
      'a tribunal for land matters, which the Governor may create'), 1,
     'Article 323A allows Parliament, and only Parliament, to establish an administrative tribunal '
     'for the adjudication of disputes on recruitment and conditions of service of public '
     'servants.',
     'Option 2 is chosen because 323B is the article on tribunals for other matters, and it names '
     'land reforms and revenue among them; the two articles are one digit apart and read alike.'),
    ('P-U-010', 'UPSC', '6', 'Which of the following statements about the acquisition of '
     'citizenship by birth in India is correct as the law stands?',
     ('A person born in India on or after 3 December 2004 is a citizen by birth',
      'A person born in India is a citizen by birth unless a parent is a foreign diplomat',
      'A person born in India on or after 1 July 1987 is a citizen by birth whatever the parents',
      'A person born in India after 3 December 2004 is a citizen only if both parents are '
      'citizens, or one is a citizen and the other is not an illegal migrant'), 4,
     'The Citizenship Act as amended in 2003 requires, for a birth on or after 3 December 2004, '
     'that both parents be citizens or one be a citizen and the other not an illegal migrant.',
     'Option 3 is chosen because the amendment of 1987 does make birth a ground without any '
     'condition of the parents; the condition arrived with the amendment of 2003.'),
    ('P-U-011', 'UPSC', '7', 'The Ninth Schedule',
     ('gives a law placed in it immunity from any challenge whatever',
      'gives a law placed in it immunity from a challenge under Part III, and since 2007 a law '
      'placed in it after 24 April 1973 may be tested against the basic structure',
      'has been struck down by the Supreme Court in I. R. Coelho',
      'protects only a land reform law, and no other kind of law'), 2,
     'Article 31B protects a law in the Ninth Schedule from a challenge under Part III, and the '
     'court in I. R. Coelho in 2007 held that an entry made after Kesavananda does not escape a '
     'challenge on the ground of the basic structure.',
     'Option 1 is chosen because the article says the law shall not be deemed void on the ground '
     'of a Part III right, which is not the same as no challenge at all.'),
    ('P-U-012', 'UPSC', '13', 'Which of the following is not a function of the Public Accounts '
     'Committee of Parliament?',
     ('The examination of the appropriation accounts and the report of the Comptroller',
      'The examination of the accounts of a public undertaking',
      'The examination of the expenditure of a ministry on a policy decision of the Cabinet',
      'The examination of the report of the Comptroller on the accounts of a State'), 3,
     'The committee examines the accounts and the report of the Comptroller and the accounts of '
     'public undertakings, and it does not sit in judgment on a policy decision, which is the '
     'line the Estimates Committee also keeps.',
     'Option 4 is the trap of jurisdiction: the Comptroller reports on the accounts of the States '
     'too, and the committee of Parliament does not examine a State account as a State matter.'),
    ('P-S-001', 'STATE', '21', 'In Maharashtra, the three tier structure of panchayats is',
     ('Gram Panchayat, Panchayat Samiti and Zilla Parishad',
      'Gram Panchayat, Janpad Panchayat and Zila Panchayat',
      'Village Panchayat, Taluk Panchayat and Zilla Panchayat',
      'Gram Panchayat, Mandal Parishad and Zilla Parishad'), 1,
     'The Maharashtra Act of 1961, continued under the Seventy-third Amendment, names the three '
     'tiers as the Gram Panchayat, the Panchayat Samiti and the Zilla Parishad.',
     'Option 2 is the Madhya Pradesh names, which are correct in the State and wrong in '
     'Maharashtra; the item is the reason the other State commissions get their own column.'),
    ('P-S-002', 'STATE', '22', 'The Sixth Schedule applies to which of the following?',
     ('Assam, Meghalaya, Tripura and Mizoram', 'Assam, Nagaland and Manipur',
      'Assam, Arunachal Pradesh and Sikkim', 'Meghalaya, Mizoram and Nagaland'), 1,
     'Paragraph 20 of the Sixth Schedule and its entries name the tribal areas of Assam, '
     'Meghalaya, Tripura and Mizoram; the other north eastern States are governed by Article 371 '
     'and its lettered clauses.',
     'Option 4 is chosen because Nagaland has a special article of its own, 371A, which looks in '
     'the index like a Schedule and is not one.'),
    ('P-S-003', 'STATE', '19', 'The Inter-State Council under Article 263 was constituted in',
     ('1985, on the recommendation of the Sarkaria Commission',
      '1990, on the recommendation of the Sarkaria Commission',
      '1998, on the recommendation of the Venkatachaliah Commission',
      '2002, on the recommendation of the Punchhi Commission'), 2,
     'The Council was constituted in 1990 by a Presidential order on the recommendation of the '
     'Sarkaria Commission of 1983 to 1987, and Article 263 had been unused until then.',
     'Option 1 is chosen because the Sarkaria Commission reported in 1987; the order followed in '
     '1990, and the report is not the constitution of the body.'),
    ('P-S-004', 'STATE', '23', 'The State Election Commissioner is appointed by',
     ('the President, and removed in the manner of a High Court judge',
      'the Governor, and removed in the manner of a High Court judge',
      'the Chief Minister, and removed by the Assembly',
      'the Election Commission of India, and removed by that Commission'), 2,
     'Article 243K provides that the superintendence of a panchayat election is vested in a State '
     'Election Commission, whose commissioner is appointed by the Governor and removed only in '
     'the manner provided for the removal of a judge of a High Court.',
     'Option 4 is chosen by readers who read the Election Commission of India into every election; '
     'the panchayat poll is the State Commission\'s and not the Commission\'s.'),
    ('P-S-005', 'STATE', '27', 'The All India Services are created under Article 312 by',
     ('a resolution of the Council of States, passed by a majority of the members present and '
      'voting', 'an Act of Parliament, passed by a simple majority',
      'a resolution of both Houses of Parliament together',
      'an order of the President, on the advice of the Cabinet'), 1,
     'Article 312 allows the Council of States, if it resolves by a majority of the members '
     'present and voting that it is necessary in the national interest, to have Parliament create '
     'an All India Service, and the service is then created by an Act.',
     'Option 2 is chosen because every service statute is an Act of Parliament; the Act cannot be '
     'passed until the Council of States has resolved, and the resolution is the gate.'),
    ('P-S-006', 'STATE', '17', 'The subordinate judiciary in a State is under the control of',
     ('the Governor, acting on the advice of the Council of Ministers',
      'the High Court, under Article 235', 'the Public Service Commission, under Article 315',
      'the Supreme Court, under Article 32'), 2,
     'Article 235 vests the control over the district courts and the courts subordinate to them '
     'in the High Court, and the control covers posting, promotion and the grant of leave.',
     'Option 1 is chosen because the Governor appoints the district judges under Article 233; the '
     'appointment is the Governor\'s and the control is the High Court\'s.'),
]
