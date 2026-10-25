#!/usr/bin/env python3
"""Surgical register fixes in polity/book/src/02-making-of-constitution.html."""
import sys

P = 'polity/book/src/02-making-of-constitution.html'
REPL = [
('Read the five rungs as a chain of custody.', 'The five rungs form a chain of custody.'),
('Every objection to the Assembly attacks one of those links, which is why the objection is easier to answer when the link is named.',
 'Every objection to the Assembly attacks one of those links, and the objection is more easily answered when the link is named.'),
('it published the arithmetic of the body, in a plan dated', 'it published the composition of the body, in a plan dated'),
("Each of the three accepted something it had publicly rejected, which is why the Assembly's mandate has been questioned ever since.",
 "Each of the three accepted something it had publicly rejected, and the mandate of the Assembly has been questioned ever since."),
('and the rulers were in no hurry, which is why most of those seats were still empty when the Assembly first sat and why the body that met in December was smaller than the body the plan had designed.',
 'and the rulers were in no hurry, so that most of those seats were still empty when the Assembly first sat, and the body that met in December was smaller than the body the plan had designed.'),
('Members were not chosen by voters but by the members of the provincial assemblies, and were chosen <b>by community</b>, in constituencies that mirrored the communal award.',
 'Members were not chosen by the voters. They were chosen by the members of the provincial assemblies, and chosen <b>by community</b>, in constituencies that mirrored the communal award.'),
('The arithmetic of the boycott deserves a line of its own.', 'The effect of the boycott requires a paragraph of its own.'),
('Both descriptions fit the same set of facts, which is why the argument has never been closed by evidence.',
 'Both descriptions fit the same set of facts, and the argument has never been closed by evidence.'),
('Its first sentence is the hinge of the whole course: the Assembly resolved',
 'Its first sentence states the position on which the whole course rests: the Assembly resolved'),
('This is the fact behind the third charge in 3B, and it is worth stating plainly.', 'That fact underlies the third charge in 3B.'),
('A man with no votes and a pen is exactly what a drafting committee needs, which is why the phrase Father of the Constitution attaches to him and not to Nehru or Patel',
 'A man without votes and with a pen is what a drafting committee requires, and the description Father of the Constitution attaches to him and not to Nehru or Patel'),
('<span class="n">2.9</span>Three readings, and the arithmetic of the time',
 '<span class="n">2.9</span>Three readings, and the time taken'),
('One question about the third reading is asked more often than its importance deserves, and it is worth settling here.',
 'One question about the third reading is asked more often than its importance warrants, and is settled here.'),
('and the difference between those two achievements tells you what kind of body it was.',
 'and the difference between those two achievements indicates what kind of body it was.'),
('it is a text with equal authority in its own language, which is why the Hindi Preamble can be quoted as law and not as paraphrase.',
 'it is a text with equal authority in its own language, so that the Hindi Preamble may be quoted as law and not as paraphrase.'),
('<span class="n">2.15</span>The exam lens: what is actually asked',
 '<span class="n">2.15</span>Examination relevance: the forms of question'),
('Four kinds of question come from this chapter, and each has a fixed shape. The first asks for a date, and the trap is the difference between adoption, signature and commencement. The second asks for a number, and the traps are 389 against 299, 296 against 292, and 207 against 211. The third asks for a name, and the trap is the committee:',
 'Four forms of question arise from this chapter, and each has a settled shape. The first asks for a date, the error being a confusion of adoption, signature and commencement. The second asks for a number, the errors being 389 against 299, 296 against 292, and 207 against 211. The third asks for a name, the error being the committee:'),
('<b>The arithmetic of time.</b>', '<b>The time taken.</b>'),
]


