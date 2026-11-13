"""Sixty doctrines, and the case each one comes from.

One row per judgment: the case, the year, the strength of the bench where it is
recorded, the doctrine the judgment established in one sentence, and what later
judgments did to it. The card that prints these rows is generated, so the rows are
here and the page is not: a doctrine typed into a page is a doctrine that drifts
from the case it came from.

Bench strength is the number of judges who sat. Where the record is uncertain the
row says so in the bench column rather than guessing a number.

Each row also carries the words a search for the case in the book looks for, so the
generator can name the station that treats the case instead of being told it. A row
whose case no station treats prints that fact and is counted, because a doctrine
index that quietly leaves out the case is an index of nothing.
"""

# case, year, bench, doctrine, later status, search key
DOCTRINES = [
    ('A. K. Gopalan v. State of Madras', 1950, '6',
     'Article 21 is read as a guarantee of procedure established by law and nothing more, so a '
     'detention under a law that prescribes a procedure is lawful however unfair the procedure.',
     'Overruled in effect by Maneka Gandhi in 1978, and the wider reading of Article 21 is the '
     'law today.', 'Gopalan'),
    ('State of Madras v. Champakam Dorairajan', 1951, '7',
     'A communal reservation in admission that rests on caste alone is void under Article 29(2), '
     'and a directive principle cannot override a fundamental right.',
     'The First Amendment answered it with Article 15(4), and the case is the reason that clause '
     'exists.','Champakam'),
    ('State of West Bengal v. Anwar Ali Sarkar', 1952, '7',
     'A special court that tries one class of offence by a procedure different from the ordinary '
     'one is void under Article 14 unless the classification is reasonable.',
     'Followed, and the reason every special court since has had to justify its class.', 'Anwar Ali'),
    ('State of Bihar v. Kameshwar Singh', 1952, '5',
     'A zamindari abolition law is a measure of agrarian reform and is protected by Article 31A, '
     'but the compensation must not be illusory.',
     'Superseded in practice by the Ninth Schedule and Article 31B.', 'Kameshwar'),
    ('Shankari Prasad v. Union of India', 1951, '5',
     'A constitutional amendment is not a law within Article 13(2), so an amendment that takes '
     'away a fundamental right cannot be challenged as a violation of Part III.',
     'Overruled by Golak Nath in 1967 and restored in substance by Kesavananda in 1973.',
     'Shankari Prasad'),
    ('Sajjan Singh v. State of Rajasthan', 1965, '5',
     'The power under Article 368 extends to any provision of the Constitution, and the words '
     'amendment of the Constitution are not read down to exclude Part III.',
     'Overruled by Golak Nath, and the dissent of Hidayatullah is the doctrine that survived.',
     'Sajjan Singh'),
    ('Golak Nath v. State of Punjab', 1967, '11',
     'A fundamental right cannot be taken away by an amendment of the Constitution, because an '
     'amendment is a law within Article 13(2).',
     'Overruled by Kesavananda, which kept the reasoning that an amendment is subject to a '
     'basic structure.','Golak Nath'),
    ('R. C. Cooper v. Union of India', 1970, '11',
     'The validity of a law is judged by its effect on a right and not by the form of the '
     'statute, so a bank nationalisation law is tested against Article 31 and not only against '
     'Article 19(1)(f).',
     'Approved and extended, and the approach applies to every law tested under Part III.',
     'Cooper'),
    ('Madhav Rao Scindia v. Union of India', 1971, '11',
     'The order derecognising the rulers is void, because Article 291 and Article 362 could not '
     'be emptied by an executive order where a constitutional guarantee had been given.',
     'Answered by the Twenty-sixth Amendment in the same year, which abolished the privy purses '
     'by law.', 'Madhav Rao'),
    ('Kesavananda Bharati v. State of Kerala', 1973, '13',
     'Parliament may amend any provision of the Constitution but may not damage its basic '
     'structure, and the power under Article 368 is a constituent power within that limit.',
     'The doctrine of the basic structure, applied in every case of amendment since.', 'Kesavananda'),
    ('Indira Nehru Gandhi v. Raj Narain', 1975, '5',
     'A law that validates an election the court has set aside, and removes the adjudication of '
     'it from the courts, damages the basic structure and is void.',
     'Applied, and the free and fair election is part of the basic structure because of it.',
     'Indira Nehru'),
    ('State of Kerala v. N. M. Thomas', 1976, '7',
     'Article 16(4) is not an exception to Article 16(1) but a facet of equality, so a '
     'preference given to a backward class in a service is a way of achieving equality.',
     'The reasoning on Article 16(4) has been followed in every reservation case since.',
     'N. M. Thomas'),
    ('Maneka Gandhi v. Union of India', 1978, '7',
     'The procedure under Article 21 must be just, fair and reasonable, and Article 14, 19 and 21 '
     'are read together as one guarantee.',
     'The foundation of the modern Article 21 jurisprudence.', 'Maneka'),
    ('Sunil Batra v. Delhi Administration', 1978, '5',
     'A prisoner retains the rights that are not taken from him by the sentence, and Article 21 '
     'follows him into the cell.',
     'Followed in the prison reform cases and in the right to legal aid.', 'Sunil Batra'),
    ('Minerva Mills v. Union of India', 1980, '5',
     'The power of judicial review and the balance between Part III and Part IV are parts of the '
     'basic structure, so a clause that makes a directive principle law immune from challenge is '
     'void.',
     'Followed, and section 4 of the Forty-second Amendment was struck down by it.', 'Minerva'),
    ('Waman Rao v. Union of India', 1981, '5',
     'The Ninth Schedule protects a law placed in it before 24 April 1973, which is the date of '
     'Kesavananda, and an amendment after that date may be tested against the basic structure.',
     'The rule the later Ninth Schedule cases apply.', 'Waman Rao'),
    ('S. P. Gupta v. Union of India', 1981, '7',
     'The Chief Justice of India has a primacy in the appointment of judges, and the court '
     'recognised the collegium in the judges transfer case.',
     'Developed by the Second Judges case in 1993.', 'S. P. Gupta'),
    ('Olga Tellis v. Bombay Municipal Corporation', 1985, '5',
     'The right to livelihood is part of the right to life, so a pavement dweller may not be '
     'removed without a procedure that hears him.',
     'Followed in the eviction and resettlement cases.', 'Olga Tellis'),
    ('Union of India v. Tulsiram Patel', 1985, '5',
     'The pleasure doctrine in Article 310 is subject to Article 311, and a dismissal without '
     'inquiry is permitted only in the situations the proviso to Article 311(2) names.',
     'The leading reading of Article 311 today.', 'Tulsiram'),
    ('M. C. Mehta v. Union of India', 1987, '3',
     'An enterprise that carries on a hazardous activity owes an absolute and non-delegable duty '
     'to the community, and the court can award compensation on that principle.',
     'The principle of absolute liability, applied in the Bhopal litigation and after.', 'Oleum'),
    ('Bijoe Emmanuel v. State of Kerala', 1986, '3',
     'A pupil who stands for the national anthem out of respect but does not sing it does not '
     'commit an offence, because the right to profess religion covers the silence.',
     'Followed on the freedom of conscience and the limits of a patriotic formality.',
     'Bijoe Emmanuel'),
    ('Mohd. Ahmed Khan v. Shah Bano Begum', 1985, '5',
     'A divorced Muslim woman is entitled to maintenance under section 125 of the Code of '
     'Criminal Procedure, because the section applies to every citizen whatever the personal law.',
     'Nullified for Muslim women by the Act of 1986, and the question of a uniform civil code '
     'remains open under Article 44.', 'Shah Bano'),
    ('R. C. Sood v. High Court of Judicature at Rajasthan', 1987, '3',
     'A judge of a High Court may not be transferred without the consent of the Chief Justice of '
     'India, and the transfer is subject to judicial review on limited grounds.',
     'The rule that the later transfer cases state and refine.', 'R. C. Sood'),
    ('Indra Sawhney v. Union of India', 1992, '9',
     'A reservation under Article 16(4) cannot exceed fifty per cent of the posts, the creamy '
     'layer must be excluded, and a reservation in promotion is not required by Article 16(4).',
     'The fifty per cent rule stands, a consequential seniority in promotion was added by the '
     'Eighty-fifth Amendment, and the creamy layer was extended to it in 2024.', 'Indra Sawhney'),
    ('S. R. Bommai v. Union of India', 1994, '9',
     'The floor of the House is the only test of majority, a proclamation under Article 356 is '
     'subject to judicial review, and the House may not be dissolved before Parliament has '
     'considered the proclamation.',
     'The governing case on Article 356 and on the floor test.', 'Bommai'),
    ('Supreme Court Advocates-on-Record Association v. Union of India', 1993, '9',
     'The opinion of the Chief Justice of India, formed in consultation with the senior judges, '
     'has primacy in a judicial appointment, and the executive may not override it.',
     'Extended by the Third Judges case of 1998 and protected in 2015 when the Commission was '
     'struck down.', 'Advocates-on-Record'),
    ('Vishaka v. State of Rajasthan', 1997, '3',
     'International conventions may be read into the fundamental rights where there is no '
     'domestic law, and the guidelines on sexual harassment at the workplace apply until a law '
     'is made.',
     'Replaced by the Act of 2013, which enacted the guidelines.', 'Vishaka'),
    ('D. K. Basu v. State of West Bengal', 1997, '2',
     'The eleven requirements of an arrest are mandatory, and a custodial death is presumed to '
     'be caused by the police unless the contrary is shown.',
     'Followed in the custodial death cases, and the requirements are read with Article 22.',
     'D. K. Basu'),
    ('Samatha v. State of Andhra Pradesh', 1997, '3',
     'A mining lease in a Scheduled Area may be granted to a co-operative of the Scheduled '
     'Tribes or to the State, and not to a private company, for the land is protected by the '
     'Fifth Schedule.',
     'Followed in the cases on tribal land and the Fifth Schedule.', 'Samatha'),
    ('Vellore Citizens Welfare Forum v. Union of India', 1996, '3',
     'The precautionary principle and the polluter pays principle are part of the law of the '
     'land, and sustainable development is read into Article 21.',
     'The environmental doctrine applied in the later pollution cases.', 'Vellore'),
    ('Kihoto Hollohan v. Zachillhu', 1992, '5',
     'The Tenth Schedule is valid, the decision of the presiding officer on a defection is '
     'subject to judicial review, and paragraph 7 of the Schedule is struck down for want of '
     'ratification.',
     'The governing case on the anti-defection law.', 'Kihoto'),
    ('S. R. Chaudhuri v. State of Punjab', 2001, '5',
     'A defection is judged by the conduct of the member and not by the form of the resignation, '
     'and the Speaker must decide within a reasonable time.',
     'Followed in the cases on a split and on the governor invitation.',
     'S. R. Chaudhuri'),
    ('P. V. Narasimha Rao v. State', 1998, '5',
     'A member of Parliament who takes a bribe for a vote is immune under Article 105(2), '
     'because the immunity covers anything said or any vote given in Parliament.',
     'Overruled in 2024 by Sita Soren, which held that bribery is not protected by the '
     'privilege.', 'Narasimha Rao'),
    ('T. M. A. Pai Foundation v. State of Karnataka', 2002, '11',
     'A minority institution has the right to administer itself under Article 30, and the State '
     'may regulate the standard of education but may not take over the administration.',
     'The governing reading of Article 30, refined by the Inamdar case in 2005.', 'Pai Foundation'),
    ('Islamic Academy of Education v. State of Karnataka', 2003, '5',
     'The fee structure of a private unaided institution is regulated by a committee, and the '
     'admission policy of a minority institution may not be displaced by the State.',
     'Consolidated with P. A. Inamdar in 2005.', 'Islamic Academy'),
    ('P. A. Inamdar v. State of Maharashtra', 2005, '7',
     'The State may not impose its reservation policy on a private unaided institution, but the '
     'Ninety-third Amendment allows a reservation by law in a non-minority institution.',
     'The reason Article 15(5) was tested and upheld in 2022.', 'Inamdar'),
    ('I. R. Coelho v. State of Tamil Nadu', 2007, '9',
     'A law placed in the Ninth Schedule after 24 April 1973 can be tested against the basic '
     'structure, and the rights in Part III are part of that structure.',
     'The governing case on the Ninth Schedule.', 'Coelho'),
    ('Aruna Ramchandra Shanbaug v. Union of India', 2011, '5',
     'Passive euthanasia is permitted in a limited class of case under the supervision of a High '
     'Court, and the right to die with dignity is within Article 21.',
     'Replaced by the Common Cause case of 2018, which made a living will lawful.',
     'Aruna Shanbaug'),
    ('Common Cause v. Union of India', 2018, '5',
     'A competent adult may refuse medical treatment through an advance directive, and the '
     'procedure of the 2018 judgment was simplified in 2023.',
     'The law on passive euthanasia and the living will.', 'Common Cause'),
    ('NALSA v. Union of India', 2014, '2',
     'Transgender persons are a third gender for the purposes of the Constitution, and the right '
     'to identity is part of Article 21.',
     'Followed by the Act of 2019 and the judgments on equality.', 'NALSA'),
    ('Justice K. S. Puttaswamy v. Union of India', 2017, '9',
     'Privacy is a fundamental right under Article 21, and a restriction on it must pass the '
     'three tests of legality, necessity and proportionality.',
     'The governing case on privacy, applied to Aadhaar in 2018 and to the data protection law.',
     'Puttaswamy'),
    ('Shayara Bano v. Union of India', 2017, '5',
     'The practice of instant triple talaq is void as arbitrary, and a personal law that gives a '
     'husband an arbitrary power offends Article 14.',
     'Followed by the Act of 2019 that made the practice an offence.', 'Shayara Bano'),
    ('Navtej Singh Johar v. Union of India', 2018, '5',
     'Section 377 of the Penal Code is read down so that it does not apply to consensual sexual '
     'acts between adults, and dignity is part of Article 21.',
     'Followed in the cases on equality and on the rights of the individual.', 'Navtej'),
    ('Indian Young Lawyers Association v. State of Kerala', 2018, '5',
     'The exclusion of women of a certain age from a temple is not an essential religious '
     'practice, and the exclusion offends Article 25 and Article 14.',
     'The leading case on the essential practices test and on temple entry.', 'Sabarimala'),
    ('Anuradha Bhasin v. Union of India', 2020, '3',
     'An order that suspends internet services must be published, must be reasoned and must be '
     'subject to review, and indefinite suspension is impermissible.',
     'The governing case on the suspension of telecom services.', 'Anuradha Bhasin'),
    ('In Re: Prashant Bhushan', 2020, '3',
     'The contempt jurisdiction is used to protect the administration of justice and not the '
     'reputation of a judge, and a fair criticism of a judgment is not contempt.',
     'Followed in the later cases on criticism of the judiciary.', 'Prashant Bhushan'),
    ('S. G. Vombatkere v. Union of India', 2022, '3',
     'A criminal law that penalises a speech offence must satisfy the test of proportionality, '
     'and the section on sedition was stayed in the round of 2022.',
     'The stay stands, and the provision is still on the statute book.', 'Vombatkere'),
    ('Kaushal Kishor v. State of Uttar Pradesh', 2023, '5',
     'A minister who makes a hate speech is answerable to the law of torts and to the criminal '
     'law, and the remedy under Article 32 against the State is available where the State fails '
     'to act.',
     'The governing case on the speech of a minister and Article 19(2).', 'Kaushal Kishor'),
    ('Rojer Mathew v. South Indian Bank', 2019, '5',
     'A tribunal that replaces the jurisdiction of a High Court must satisfy the test of '
     'independence, and the Tribunal Rules of 2017 were struck down for the executive control '
     'they gave.',
     'The governing case on tribunals under Article 323A and 323B.', 'Rojer Mathew'),
    ('Madras Bar Association v. Union of India', 2021, '5',
     'The National Company Law Appellate Tribunal must be headed by a judge or a person with the '
     'qualification the statute states, and the vacancies in the tribunals are a matter for the '
     'court.',
     'Followed in the cases on tribunal appointments.', 'Madras Bar'),
    ('Vodafone International Holdings v. Union of India', 2012, '5',
     'A transaction is to be taxed on its substance in the hands of the assessee, and a '
     'retrospective amendment that changes the charge is tested against Article 265.',
     'Answered by the retrospective amendment of 2012, which was applied in the Cairn case.',
     'Vodafone'),
    ('Rajendra N. Shah v. Union of India', 2021, '3',
     'The Eighty-fourth and the Ninety-seventh Amendments, which extended the freeze on the '
     'allocation of seats and changed the terms of a municipal election, were struck down for '
     'want of ratification under Article 368(2).',
     'The reason the freeze on delimitation and Parts IX and IXA are read with care today.',
     'Rajendra Shah'),
    ('Anoop Baranwal v. Union of India', 2023, '5',
     'The appointment of the Election Commissioners is made by a committee of the Prime '
     'Minister, the Leader of the Opposition and the Chief Justice of India, until Parliament '
     'makes a law.',
     'Replaced in practice by the Act of 2023, which removed the Chief Justice from the '
     'committee.', 'Anoop Baranwal'),
    ('Association for Democratic Reforms v. Union of India', 2024, '5',
     'The electoral bond scheme is unconstitutional, because it violates the right to '
     'information under Article 19(1)(a) and permits a donation through a bank the donor does '
     'not have to name.',
     'The scheme was struck down on 15 February 2024 and the bonds were ordered disclosed.',
     'electoral bond'),
    ('Mobarik Ali Ahmed v. State of Bombay', 1957, '3',
     'A citizen of India cannot be tried by a special court for an offence committed abroad when '
     'the ordinary law provides for it, and Article 20 protects the accused.',
     'Followed in the cases on a special court and Article 20.', 'Mobarik'),
    ('A. K. Roy v. Union of India', 1982, '5',
     'The National Security Act is valid, but Article 22(5) requires the grounds of detention to '
     'be communicated and the detention to be reviewed by an advisory board.',
     'Followed in the preventive detention cases.', 'A. K. Roy'),
    ('K. Veeraswami v. Union of India', 1991, '5',
     'A judge of a High Court or of the Supreme Court may be prosecuted for a criminal offence '
     'with the sanction of the Chief Justice of India, and not otherwise.',
     'Followed in the cases on the prosecution of a judge.', 'Veeraswami'),
    ('Unni Krishnan v. State of Andhra Pradesh', 1993, '5',
     'The right to education is implicit in Article 21 for a child up to fourteen years, and the '
     'State must provide it.',
     'Given express effect by Article 21A through the Eighty-sixth Amendment in 2002.',
     'Unni Krishnan'),
    ('Rameshwar Prasad v. Union of India', 2006, '5',
     'The dissolution of the Assembly before the proclamation of President rule was considered '
     'by Parliament was unconstitutional, and Article 356 does not permit a government to be '
     'made in the dark.',
     'Followed with S. R. Bommai in every case on Article 356.', 'Rameshwar Prasad'),
    ('Nabam Rebia v. Deputy Speaker', 2016, '5',
     'The Governor may not summon, message or advance the business of a House in a manner that '
     'interferes with the powers of the Speaker, and Article 174 is to be read with Article '
     '163.',
     'The governing case on the Governor and the summoning of a House.', 'Nabam Rebia'),
]
