"""The 106 amendments, as the register reads them.

One row per Constitution Amendment Act: the number, the year, the subject in a
line, and what the amendment did that a paper can still ask about. The register
of `tools/build_amendments_register.py` adds to each row the sections and the
articles the footnotes of the Constitution name, and the commencement dates those
footnotes carry, so a row is made of two halves: what the Act says it is, and
where the text of the Constitution records it.

Nothing here is a quotation of an Act. The subject and the effect are the reading
of the amendment, and the derived columns beside them are the text's own record,
which is why the register can be checked against the bare text and this table
cannot be checked against anything except the Acts themselves.

Last full read of the list: 1 November 2026, against the bare text updated to the
106th Amendment.
"""

# number, year, subject, effect
AMENDMENTS = [
    (1, 1951, 'Land reform and free speech',
     'Added the Ninth Schedule and Articles 31A and 31B so that a land reform law could not be '
     'struck down for taking property, and added the three grounds on which the freedom of '
     'speech in Article 19(1)(a) may reasonably be restricted.'),
    (2, 1952, 'Representation in the House of the People',
     'Replaced the original scale of representation in Article 81, which had been fixed to a '
     'ceiling of 500 members, with one member for a stated population, and removed the '
     'requirement that every State have at least one member for every half million.'),
    (3, 1954, 'Concurrent power over trade and industry',
     'Moved the control of trade and industry in the public interest from the State List to the '
     'Concurrent List, so that Parliament could legislate on it as well as a State.'),
    (4, 1955, 'Property, trade and the Ninth Schedule',
     'Extended Article 31A to a wider class of estate, made Article 305 subject to Article 303, '
     'and put more land reform statutes into the Ninth Schedule.'),
    (5, 1955, 'Formation of new States',
     'Required the President to obtain the opinion of the State legislature before a Bill under '
     'Article 3 altered its area or name, and allowed the time limit for that opinion to be '
     'fixed by the President.'),
    (6, 1956, 'Inter-State sales tax',
     'Gave Parliament the power to tax the sale of goods in the course of inter-State trade, '
     'added Article 269 and Article 286, and moved the taxes on railway fares and freights into '
     'the Union List.'),
    (7, 1956, 'Reorganisation of the States',
     'Abolished the four categories of State and the Part B States, restructured the Union and '
     'the States under Articles 1 and 3, and provided for the reorganisation of the States on '
     'the recommendation of the States Reorganisation Commission.'),
    (8, 1959, 'Reservation of seats extended',
     'Extended the reservation of seats for the Scheduled Castes and the Scheduled Tribes in '
     'Article 334 from ten years to twenty, and continued the nomination of Anglo-Indians.'),
    (9, 1960, 'Cession of territory',
     'Gave effect to the agreement with Pakistan on the Berubari Union and other territories, '
     'and made the cession lawful without an amendment of Article 1 for each transfer.'),
    (10, 1961, 'Dadra and Nagar Haveli',
     'Acquired Dadra and Nagar Haveli as a Union territory by adding it to Article 240, after '
     'the territory had been liberated from Portuguese administration.'),
    (11, 1961, 'Election of the Vice-President',
     'Replaced the joint sitting of the two Houses with an electoral college for the election of '
     'the Vice-President, so that the House of the People could not outvote the Council of '
     'States on its own.'),
    (12, 1962, 'Goa, Daman and Diu',
     'Added Goa, Daman and Diu to Article 240 as a Union territory after their liberation.'),
    (13, 1962, 'Nagaland',
     'Inserted Article 371A, which gives the Nagaland legislature a veto over any Act of '
     'Parliament on Naga customary law, land and resources, and on the administration of '
     'justice according to Naga custom.'),
    (14, 1962, 'Pondicherry',
     'Added Pondicherry to Article 240 and to the First Schedule as a Union territory, and gave '
     'the legislature created for it the powers of a State legislature.'),
    (15, 1963, 'Retirement age of High Court judges',
     'Raised the retirement age of a High Court judge from 60 to 62, and gave the judge a '
     'pension charged on the Consolidated Fund of India rather than of the State.'),
    (16, 1963, 'Oaths, and sovereignty over elections',
     'Added to the oath of a candidate for Parliament or a State legislature the affirmation '
     'that sovereignty and integrity of India would be upheld, and added the same words to '
     'Article 19(2) as a ground of restriction.'),
    (17, 1964, 'Land acquisition',
     'Put the acquisition of land in the Ninth Schedule and widened Article 31A, so that a '
     'compulsory acquisition for a public purpose could not be challenged for inadequate '
     'compensation.'),
    (18, 1966, 'Reorganisation of Punjab',
     'Created Punjab and Haryana and the Union territory of Chandigarh, and adjusted Article 371 '
     'by omitting the reference to the Punjab.'),
    (19, 1966, 'Election petitions',
     'Took the decision of an election petition away from an election tribunal and gave it to '
     'the High Court, with an appeal to the Supreme Court under Article 136.'),
    (20, 1966, 'Removal of a Public Service Commission member',
     'Made the removal of a member of a Public Service Commission require the same procedure as '
     'the removal of a judge, with a report of the Supreme Court on a reference by the '
     'President.'),
    (21, 1967, 'Sindhi',
     'Added Sindhi to the Eighth Schedule as the fifteenth language, in recognition of the '
     'language of the Sindhi speakers who came to India at Partition.'),
    (22, 1969, 'Autonomous State of Meghalaya',
     'Inserted Article 244A, which allows Parliament to create an autonomous State within Assam '
     'and to give it a legislature or a Council of Ministers of its own.'),
    (23, 1969, 'Reservation in Nagaland',
     'Suspended the reservation of seats for the Scheduled Tribes in the Nagaland Assembly, and '
     'allowed the Governor to nominate the members who were to represent the tribes until the '
     'suspension ended.'),
    (24, 1971, 'Amendment of the Constitution',
     'Made the amendment of the Constitution an express power of Parliament by adding Article '
     '13(4) and recasting Article 368, so that a constitutional amendment was said to be made '
     'under Article 368 and not under Article 13.'),
    (25, 1971, 'Property, and the balance with the directive principles',
     'Inserted Article 31C, which protects a law giving effect to Articles 39(b) and 39(c) from '
     'a challenge under Articles 14 and 19, and allowed the acquisition of property to be '
     'challenged only for inadequacy of the amount.'),
    (26, 1971, 'Privy purses',
     'Abolished the privy purses and the privileges of the former rulers, derecognised their '
     'titles, and deleted Articles 291 and 362 and the entries in the Fifth Schedule that gave '
     'them their income.'),
    (27, 1971, 'Reorganisation of the north east',
     'Made the existing laws of the north eastern territories continue after reorganisation, and '
     'gave the Governor of Assam and the administrators of the Union territories the powers the '
     'reorganisation required.'),
    (28, 1972, 'Service conditions of the old Indian Civil Service',
     'Inserted Article 312A, which allowed Parliament to vary or repeal a condition of service '
     'of an officer of the Indian Civil Service appointed before 15 August 1947.'),
    (29, 1972, 'Kerala land reforms',
     'Added two Kerala land reform Acts to the Ninth Schedule, after the Supreme Court had struck '
     'them down in the earlier rounds of the case.'),
    (30, 1974, 'Valuation of property in appeals',
     'Changed the value by which an appeal reaches the Supreme Court in a civil case, so that '
     'the amount of the subject matter rather than the value of the property decided the forum.'),
    (31, 1973, 'Size of the House of the People',
     'Raised the ceiling in Article 81 from 500 to 545 and adjusted the representation of the '
     'States, in a decade in which the population had outgrown the first allocation of seats.'),
    (32, 1973, 'Andhra Pradesh',
     'Inserted Article 371D and 371E, which created an administrative tribunal for Andhra '
     'Pradesh and provided for admission to the educational institutions of the State on a local '
     'basis.'),
    (33, 1974, 'Resignation of a member',
     'Required the resignation of a member of Parliament or of a State legislature to be in '
     'writing in the member own hand, and allowed the presiding officer to inquire whether it '
     'was genuine.'),
    (34, 1974, 'Land reform statutes',
     'Added a set of State land reform laws to the Ninth Schedule and made the amendment of '
     'those entries subject to the same protection.'),
    (35, 1974, 'Sikkim',
     'Made Sikkim an associate State of the Union under a new Article 2A and a Tenth Schedule, '
     'on the terms of the treaty of 1973.'),
    (36, 1975, 'Sikkim a State',
     'Made Sikkim the twenty second State of the Union, repealed Article 2A and the Tenth '
     'Schedule, and gave the new State one seat in the Council of States and one in the House of '
     'the People.'),
    (37, 1975, 'Arunachal Pradesh',
     'Gave Arunachal Pradesh a legislature and a Council of Ministers of its own under Article '
     '239A, as a Union territory with a House of 30 members.'),
    (38, 1975, 'Ordinances',
     'Made the promulgation of an ordinance by the President, Governor or administrator a power '
     'exercisable on the aid and advice of the Council of Ministers, and made an ordinance '
     'promulgated while a House was dissolved subject to the new House.'),
    (39, 1975, 'Election disputes',
     'Made an election petition pass to the High Court alone, removed the election tribunal, and '
     'put the decision of the petition beyond challenge in the House concerned.'),
    (40, 1976, 'Land reform statutes',
     'Added a further group of State land reform laws to the Ninth Schedule, in the round of '
     'amendments that followed the Twenty-ninth.'),
    (41, 1976, 'Retirement age of a Public Service Commission member',
     'Raised the retirement age of a member of a State Public Service Commission from 60 to 62 '
     'and made the removal of a member follow the procedure of Article 317.'),
    (42, 1976, 'The amendment the newspapers called the mini Constitution',
     'Added the words socialist, secular and integrity of the nation to the Preamble, moved '
     'education, forests, weights and measures and the protection of wild animals to the '
     'Concurrent List, added Part IVA and the ten fundamental duties, and cut the power of the '
     'courts under Articles 131, 226 and 368.'),
    (43, 1977, 'Repeal of the Forty-second',
     'Repealed the provisions of the Forty-second Amendment that had put a law giving effect to '
     'the directive principles beyond the courts, and restored the jurisdiction the earlier '
     'amendment had cut.'),
    (44, 1978, 'Property, emergency and the courts',
     'Removed the right to property from Part III by deleting Articles 19(1)(f) and 31, made '
     'Article 300A the guarantee against deprivation without authority of law, and rewrote '
     'Articles 352, 356 and 359 so that an emergency could not be declared on internal '
     'disturbance and a proclamation had to be approved by a special majority.'),
    (45, 1980, 'Reservation of seats extended',
     'Extended the reservation of seats for the Scheduled Castes and the Scheduled Tribes in '
     'Article 334 to 1990, and allowed the reservation in the Assemblies of the States that had '
     'not yet been covered.'),
    (46, 1982, 'Land reform statutes',
     'Added land reform laws of more States to the Ninth Schedule, continuing the practice begun '
     'with the First Amendment.'),
    (47, 1984, 'Land reform statutes',
     'Added further State land reform laws to the Ninth Schedule, among them the laws of States '
     'that had passed them after the earlier amendment.'),
    (48, 1984, 'President rule in Punjab',
     'Made the proclamation of President rule in Punjab of 1983 continue beyond one year by '
     'amending Article 356(5), because the conditions of Article 356(4) could not be met on the '
     'floor of the House.'),
    (49, 1984, 'Tripura',
     'Gave the Tripura Tribal Areas District Council the protection of the Sixth Schedule, so '
     'that its law on land and custom could not be displaced by the State legislature.'),
    (50, 1984, 'Service conditions of Public Service Commission staff',
     'Made the conditions of service of the staff of the Union and State Public Service '
     'Commissions a matter for the President and the Governor, and required the approval of '
     'Parliament or the legislature for a change.'),
    (51, 1984, 'Reservation in the north east',
     'Provided for the reservation of seats for the Scheduled Tribes in the Assemblies of '
     'Nagaland, Meghalaya and Arunachal Pradesh, and for the nomination of members in Nagaland '
     'until the reservation could be made.'),
    (52, 1985, 'The Tenth Schedule, and the anti-defection law',
     'Inserted the Tenth Schedule, which disqualifies a member who voluntarily gives up the '
     'membership of the party on whose ticket the member was elected, and made the decision of '
     'the presiding officer final.'),
    (53, 1986, 'Mizoram',
     'Gave Mizoram a legislature and a Council of Ministers of its own under Article 239A, in the '
     'step that led to statehood four years later.'),
    (54, 1986, 'Salary and pension of High Court judges',
     'Raised the salary of a High Court judge and the pension of a judge who had served in the '
     'High Court and the Supreme Court, and charged them on the Consolidated Fund of India.'),
    (55, 1986, 'Arunachal Pradesh',
     'Provided for a State legislature for Arunachal Pradesh in place of the House it had as a '
     'Union territory, on the way to statehood.'),
    (56, 1987, 'Goa',
     'Made Goa a State and gave the new State a Legislative Assembly, on the day the Union '
     'territory of Goa, Daman and Diu was divided.'),
    (57, 1987, 'Nagaland and Mizoram',
     'Reserved seats for the Scheduled Tribes in the Assemblies of Nagaland and Mizoram and '
     'adjusted the number of seats in the Assemblies of the States that had been given '
     'statehood.'),
    (58, 1987, 'Mizoram',
     'Gave effect to the agreement with the Mizo National Front on the terms of statehood, and '
     'provided for the provisional legislative assembly of the new State.'),
    (59, 1988, 'Emergency in Punjab',
     'Amended Article 356 and Article 359 to allow the proclamation of emergency in Punjab to '
     'continue, and to suspend Articles 21 and 22 during it.'),
    (60, 1988, 'Tax on professions and callings',
     'Widened the ceiling on a tax on professions, trades, callings and employments in Article '
     '276 from 250 rupees to 2,500 rupees a person in a year.'),
    (61, 1988, 'The voting age',
     'Reduced the voting age for the House of the People and the Legislative Assemblies from 21 '
     'to 18 by amending Article 326, without altering the rest of the qualification.'),
    (62, 1989, 'Reservation of seats extended',
     'Extended the reservation of seats for the Scheduled Castes and the Scheduled Tribes in the '
     'House of the People and the Assemblies to 2000, and continued the nomination of '
     'Anglo-Indians to the same year.'),
    (63, 1989, 'Repeal of the Punjab amendment',
     'Repealed the Fifty-ninth Amendment, so that the emergency in Punjab came to an end and '
     'the Article 359 suspension of Articles 21 and 22 fell with it.'),
    (64, 1990, 'Punjab and the panchayats',
     'Extended President rule in Punjab by six months under Article 356(5) and amended Article '
     '326 read with the Punjab situation, in the period just before the seventy-third '
     'amendment.'),
    (65, 1990, 'National Commission for the Scheduled Castes and Tribes',
     'Gave the Commission in Article 338 a constitutional basis of its own, with a duty to '
     'investigate the safeguards of the Scheduled Castes and the Scheduled Tribes.'),
    (66, 1990, 'Land reform statutes',
     'Added land reform laws of the States to the Ninth Schedule, in the round that followed the '
     'forty-fourth amendment.'),
    (67, 1990, 'Punjab',
     'Extended President rule in Punjab to four years and six months, by amending Article '
     '356(4) so that the requirement of a fresh approval every six months could be met.'),
    (68, 1991, 'Punjab',
     'Extended President rule in Punjab for a further year, and continued the suspension the '
     'earlier amendments had provided for.'),
    (69, 1991, 'Delhi',
     'Gave Delhi a Legislative Assembly and a Council of Ministers under a new Article 239AA, '
     'while keeping the Union territories and public order, police and land with the Union.'),
    (70, 1992, 'National Capital Territory',
     'Made the Union territory of Delhi the National Capital Territory, with the Assembly and '
     'the Council of Ministers the sixty-ninth amendment had created, and gave its members the '
     'power to legislate on the State List and the Concurrent List entries in Article 239AA.'),
    (71, 1992, 'Konkani, Manipuri and Nepali',
     'Added Konkani, Manipuri and Nepali to the Eighth Schedule, which took the list of '
     'languages to eighteen.'),
    (72, 1992, 'Tripura',
     'Raised the number of seats reserved for the Scheduled Tribes in the Tripura Assembly, so '
     'that the share followed the population the 1971 census had recorded.'),
    (73, 1992, 'Panchayats',
     'Inserted Part IX and the Eleventh Schedule, giving a three tier panchayat structure, '
     'elections within six months of dissolution, a State Election Commission and a State '
     'Finance Commission, and reserving seats by population.'),
    (74, 1992, 'Municipalities',
     'Inserted Part IXA and the Twelfth Schedule, with three kinds of urban local body, ward '
     'committees, a District Planning Committee and a Metropolitan Planning Committee.'),
    (75, 1994, 'Rent control',
     'Amended Article 323B to allow a tribunal to hear a rent and tenancy dispute, in the round '
     'of amendments that followed the Supreme Court judgment on rent control.'),
    (76, 1994, 'Reservation in Tamil Nadu',
     'Put the Tamil Nadu reservation law in the Ninth Schedule, so that the reservation beyond '
     'fifty per cent could not be struck down for that reason in that State.'),
    (77, 1995, 'Reservation in promotion',
     'Inserted Article 16(4A), which allows a reservation in promotion for the Scheduled Castes '
     'and the Scheduled Tribes, and protected a consequential seniority from challenge.'),
    (78, 1995, 'Land reform statutes',
     'Added further State land reform laws to the Ninth Schedule, among them the laws of States '
     'that had passed them since the sixty-sixth amendment.'),
    (79, 1999, 'Reservation of seats extended',
     'Extended the reservation of seats for the Scheduled Castes and the Scheduled Tribes, and '
     'the nomination of Anglo-Indians, from 2000 to 2010.'),
    (80, 2000, 'Finance Commission',
     'Amended Articles 269 and 270 and the Union and State Lists so that the recommendations of '
     'the Finance Commission could be given effect by an order of the President rather than by '
     'an amendment, in the transition to the goods and services tax.'),
    (81, 2000, 'Backlog vacancies',
     'Inserted Article 16(4B), which allows a vacancy reserved for a year and not filled to be '
     'carried forward and treated as a separate class, so that the fifty per cent ceiling of '
     'that year does not apply to it.'),
    (82, 2000, 'Article 335',
     'Added a proviso to Article 335, which allows the relaxation of the qualifying marks for '
     'the Scheduled Castes and the Scheduled Tribes in a promotion, on the ground that the '
     'efficiency of administration is to be read with the claims of the backward classes.'),
    (83, 2000, 'Reservation in Arunachal Pradesh',
     'Removed the requirement that a reservation for the Scheduled Tribes in Arunachal Pradesh '
     'must be accompanied by a reservation in a service, so that the seats could be reserved '
     'without that condition.'),
    (84, 2001, 'Delimitation',
     'Extended the freeze on the allocation of seats to the States under Article 81 and Article '
     '170 to the census after 2026, while allowing the readjustment of the boundaries of a '
     'constituency within a State on the census of 2001.'),
    (85, 2001, 'Consequential seniority',
     'Amended Article 16(4A) so that a reservation in promotion could carry a consequential '
     'seniority, with retrospective effect from 17 June 1995.'),
    (86, 2002, 'Education a fundamental right',
     'Inserted Article 21A, which makes free and compulsory education a fundamental right for a '
     'child between six and fourteen, and recast Article 45 as a directive for early childhood '
     'care.'),
    (87, 2003, 'Delimitation on the census of 2001',
     'Allowed the delimitation of constituencies to be carried out on the census of 2001 rather '
     'than on the census on which the seats were allocated.'),
    (88, 2003, 'Service tax',
     'Inserted Article 268A, which allows a tax on services to be levied by the Union and '
     'collected and appropriated as Parliament provides, and amended Article 270.'),
    (89, 2003, 'Arunachal Pradesh',
     'Separated the Commission for the Scheduled Tribes in Arunachal Pradesh from the Commission '
     'for the Scheduled Castes and the Scheduled Tribes, so that each had the body the article '
     'named.'),
    (90, 2003, 'Assam',
     'Provided for the representation of the Scheduled Tribes and the Scheduled Castes of Assam '
     'in the Assembly, through the readjustment of the seats reserved for them.'),
    (91, 2003, 'Size of the Council of Ministers',
     'Put a ceiling on the Council of Ministers: fifteen per cent of the members of the House of '
     'the People for the Union, and fifteen per cent of the members of the Assembly, with a '
     'floor of twelve, for a State.'),
    (92, 2003, 'Bodo, Dogri, Maithili and Santhali',
     'Added Bodo, Dogri, Maithili and Santhali to the Eighth Schedule, which took the list of '
     'languages to twenty two.'),
    (93, 2005, 'Reservation in private educational institutions',
     'Inserted Article 15(5), which allows a State to make a reservation for the backward '
     'classes in a private educational institution, other than a minority institution, and '
     'amended Article 15 for that purpose.'),
    (94, 2006, 'Ministers in the Scheduled Areas',
     'Amended Article 164 to allow a State with a large Scheduled Tribe population to have a '
     'Minister for tribal welfare, and repealed the provision that had required a Minister for '
     'the Scheduled Castes and the Scheduled Tribes in Bihar and Madhya Pradesh.'),
    (95, 2009, 'Reservation of seats extended',
     'Extended the reservation of seats for the Scheduled Castes and the Scheduled Tribes, and '
     'the nomination of Anglo-Indians, from 2010 to 2020.'),
    (96, 2011, 'Odia',
     'Substituted the name Odia for Oriya in the Eighth Schedule, on the spelling the State '
     'itself had adopted.'),
    (97, 2012, 'Co-operative societies',
     'Inserted Part IXB and Article 43B, giving a co-operative society a constitutional '
     'structure: a board, a term of five years, elections by the members, and audit by an '
     'authority the State provides.'),
    (98, 2012, 'Karnataka',
     'Inserted Article 371J, which allows the Governor of Karnataka to give special '
     'responsibility for the development of the Hyderabad-Karnataka region, with a board and a '
     'reservation in education and employment there.'),
    (99, 2014, 'National Judicial Appointments Commission',
     'Replaced the collegium with a National Judicial Appointments Commission under new '
     'Articles 124A to 124C, and made the appointment of a Supreme Court or High Court judge '
     'subject to its recommendation.'),
    (100, 2015, 'Land boundary with Bangladesh',
     'Gave effect to the agreement with Bangladesh on the exchange of enclaves, by amending '
     'Article 3 and the First Schedule so that the exchange did not require a further '
     'amendment for each parcel.'),
    (101, 2016, 'Goods and services tax',
     'Added Article 246A, Article 269A and Article 279A, which give the Union and the States a '
     'concurrent power to tax goods and services and create a GST Council, and removed the '
     'earlier indirect taxes from the Union and the State Lists.'),
    (102, 2018, 'National Commission for Backward Classes',
     'Gave the National Commission for Backward Classes a constitutional basis by inserting '
     'Article 338B, and amended Article 342A to allow the President to specify the socially and '
     'educationally backward classes for each State.'),
    (103, 2019, 'Reservation for economically weaker sections',
     'Inserted Article 15(6) and Article 16(6), which allow a reservation of up to ten per cent '
     'for the economically weaker sections of the citizens, other than the backward classes '
     'already provided for.'),
    (104, 2019, 'Reservation of seats, and the Anglo-Indian nomination',
     'Extended the reservation of seats for the Scheduled Castes and the Scheduled Tribes from '
     '2020 to 2030, and ended the nomination of two Anglo-Indians to the House of the People, '
     'which ceased on 25 January 2020.'),
    (105, 2021, 'Identification of the socially and educationally backward classes',
     'Amended Article 342A and Article 366(26C) so that the States, and not only the Union, '
     'could identify the socially and educationally backward classes for the purposes of the '
     'Constitution.'),
    (106, 2023, 'Reservation of seats for women',
     'Inserted Articles 330A, 332A and 334A, which reserve one third of the seats in the House '
     'of the People, in every State Assembly and in the Assembly of the National Capital '
     'Territory for women, to take effect after the delimitation that follows the first census '
     'after the amendment.'),
]


def by_number():
    return {row[0]: row for row in AMENDMENTS}
