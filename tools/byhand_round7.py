#!/usr/bin/env python3
"""BY HAND blocks 36 to 43, the last eight, one for every remaining station.

Eight stations were without a block at the end of round 2: 2.4, 4.2, 4.5, 4.6, 4.7,
4.8, 4.9 and 4.10. Each gets the same three artifacts: a margin sketch of eight
words of label and two numbers, a note card of six bullets under sixty words, and
an answer skeleton whose marks add to the question. Every question is the
station's own heading turned into an ask, and every fact on a card is already in
that station.

    python3 tools/byhand_round7.py
"""
import re
import sys

sys.path.insert(0, "tools")
from byhand_blocks import block

B = {}

# ---------------------------------------------------------------- part two
B["p2-s4"] = block(
    "the ten mark answer on the Amending Act of 1781",
    "What did the Amending Act of 1781 settle between the Supreme Court and the "
    "Governor-General in Council? (10)",
    10,
    "answers the boundary between the Court and the Council",
    "ch01-bh-pyramid",
    ["the Court and the Council each claimed supremacy",
     "the Nandakumar affair put the conflict on the record",
     "the Touchet Committee inquired into justice in Bengal",
     "revenue matters excluded from the Court",
     "official acts of the Governor-General and Council exempt",
     "the Court keeps Calcutta and applies personal law"],
    [("opening", "1781 answered a question of sovereignty that two charters had "
      "left open, and answered it in favour of the executive", "25", 1),
     ("the instrument", "revenue matters and matters arising in the collection "
      "of revenue put outside the Court, official acts exempt, appeals from the "
      "provincial courts to the Council, and the defendant's personal law "
      "applied in Calcutta", "70", 3),
     ("the diagram", "the pyramid of courts, widest at the trial courts", "45 s", 2),
     ("the argument", "the Court hanged a man the Governor-General was trying "
      "and neither could show the other which was sovereign, the committee "
      "found two supremacies in one province, one had to yield, and in 1781 it "
      "was the Court", "80", 3),
     ("the close", "the Court keeps the town and loses the treasury, and that "
      "arrangement is the ancestor of Article 44's merely directory promise",
      "25", 1)],
    200, "s4")

# -------------------------------------------------------------- part three
B["p3-s22"] = block(
    "the fifteen mark answer on the blueprint claim",
    "The Government of India Act, 1935 was the blueprint of the Constitution of "
    "India. Critically examine. (15)",
    15,
    "answers the claim in three moves, machinery, purpose and the test",
    "ch01-bh-1935",
    ["machinery kept: three lists become the Seventh Schedule",
     "Governor to Articles 155 and 156, acting under 163",
     "Federal Court to Articles 124 to 147",
     "communal electorates struck out, reserved seats kept",
     "residuary power to the Union, Article 248",
     "1935 had no bill of rights; 1950 adds Part III and 32"],
    [("opening", "the claim is half true, and the half that is false is the "
      "half that matters: 1935 supplied the machinery and 1950 the purpose",
      "30", 2),
     ("the instrument", "321 sections and 10 schedules drawn into 59, 54 and 36 "
      "subjects, the Governor of Articles 155 and 156, the Federal Court into "
      "Articles 124 to 147, and the public service commissions into 315 to 323",
      "85", 4),
     ("the diagram", "three columns into one box, the Seventh Schedule", "45 s", 2),
     ("the argument", "communal electorates were the basis of 1935 and were "
      "removed, the veto and the residuary power were refused, a federation by "
      "accession became a Union that can reorganise its states, and the rights "
      "1935 omitted became enforceable under Article 32", "105", 4),
     ("the close", "a blueprint that could not be built and whose central device "
      "was rejected is a plan, not a model", "30", 3)],
    250, "s22")

B["p3-s25"] = block(
    "the ten mark answer on the six sketches",
    "Name the six sketches that carry this chapter, say what each one answers, "
    "and draw one of them. (10)",
    10,
    "answers the six shapes and the question each settles",
    "ch01-bh-1793",
    ["1784: two masters above, one servant below",
     "the ladder: how power was gained, rung by rung",
     "1950: the graft, what was kept and what was cut",
     "352, 356, 360: the emergency switch, three arms",
     "1919: the fork, the purse on the reserved side",
     "1935: three lists into the Seventh Schedule"],
    [("opening", "an answer diagram is drawn in the margin before the first "
      "sentence, and six shapes carry the whole chapter", "25", 1),
     ("the instrument", "each sketch is four strokes or fewer, carries eight "
      "words of label and two numbers, and is drawn in forty five seconds",
      "70", 3),
     ("the diagram", "the six shapes on one page, in the order they are learned",
      "45 s", 2),
     ("the argument", "the sketch is not decoration: it fixes the relation the "
      "answer turns on, it is what the examiner sees first, and it can be "
      "reproduced in the hall when the prose cannot", "80", 3),
     ("the close", "draw all six from memory in six minutes, then mark the one "
      "that came out wrong and redraw it twice", "25", 1)],
    200, "s25")

B["p3-s26"] = block(
    "the ten mark answer on the lexicon",
    "Define the chapter's working terms in one line each, with the instrument "
    "that gave each one. (10)",
    10,
    "answers six terms with their statute and their date",
    "ch01-bh-1765",
    ["diwani: revenue and civil justice, 1765",
     "double government: Directors and Board, 1784 to 1858",
     "dyarchy: transferred and reserved subjects, 1919 to 1937",
     "portfolio: a member holds a department, from 1859",
     "separate electorate: one community votes, 1909",
     "reserved seat: joint electorate, Poona Pact 1932"],
    [("opening", "the lexicon is a list of instruments, not of words: each term "
      "names a device and dates it", "25", 1),
     ("the instrument", "the diwani of 1765, double government from 1784, the "
      "portfolio from 1859 and recognised in 1861, dyarchy from 1919, the "
      "separate electorate from 1909 and the reserved seat from 1932", "70", 3),
     ("the diagram", "four streams into one pipe, and the pipe leaves the "
      "province", "45 s", 2),
     ("the argument", "the terms are asked as distinctions, dyarchy against "
      "double government, reserved seat against separate electorate, and the "
      "date is what separates them in the answer", "80", 3),
     ("the close", "a term without its date is a word; with its date it is an "
      "instrument", "25", 1)],
    200, "s26")

B["p3-s27"] = block(
    "the ten mark answer on the recall list",
    "Draw the machine of 1772 and state the two provisions of 1773 that answer "
    "it, without looking back. (10)",
    10,
    "answers the defect, the two provisions and the two problems they create",
    "ch01-bh-1773",
    ["the machine of 1772: London and India, one line between",
     "an order from London takes six to nine months",
     "1773: a Governor-General with a council of four",
     "1773: a Supreme Court at Calcutta",
     "the council can outvote the Governor-General",
     "the Court and the Council claim the same supremacy"],
    [("opening", "the delay is the defect and 1773 answers it twice, once in "
      "the council and once in the court", "25", 1),
     ("the instrument", "the Regulating Act of 1773, a Governor-General of "
      "Bengal with a council of four and a casting vote, and a Supreme Court at "
      "Calcutta under the charter", "70", 3),
     ("the diagram", "the chain and the fork: the Company asks, the money buys "
      "a council", "45 s", 2),
     ("the argument", "a council of four can still outvote the Governor-General "
      "three to one, and a Court with a charter of its own can refuse to "
      "register what the Council makes, so each provision creates the next "
      "problem", "80", 3),
     ("the close", "1781 is the answer to the first problem and 1786 to the "
      "second", "25", 1)],
    200, "s27")

B["p3-s28"] = block(
    "the ten mark answer on the exam hall",
    "How is the exam hall set, and how is an answer checked against the "
    "chapter rather than against the key? (10)",
    10,
    "answers the timing, the two kinds of item, and how a key is checked",
    "ch01-bh-categories",
    ["forty prelims items in twenty four minutes",
     "one item in thirty six seconds, no returning",
     "items marked with a year are previous papers",
     "items marked practice are written on this chapter",
     "twelve mains questions, with the answers",
     "the key cites the section, so check it against the text"],
    [("opening", "the hall is a timing problem before it is a knowledge "
      "problem, and the chapter sets both", "25", 1),
     ("the instrument", "forty items in twenty four minutes, thirty six seconds "
      "an item, twelve mains questions, and a key that gives the answer with "
      "the section it comes from", "70", 3),
     ("the diagram", "six categories on one line, one for each group of "
      "questions", "45 s", 2),
     ("the argument", "a previous paper tests what was asked, a practice item "
      "tests what this chapter says, and a key checked against its section is "
      "the only one of the three that can be trusted twice", "80", 3),
     ("the close", "attempt what the chapter answers, leave the rest, and mark "
      "the key, never the memory", "25", 1)],
    200, "s28")

B["p3-s29"] = block(
    "the fifteen mark answer on the fifteen verdicts",
    "Say the fifteen verdicts of the chapter in one sentence each, and give the "
    "instrument behind each. (15)",
    15,
    "answers the chapter as a recited sequence, verdict and instrument",
    "ch01-bh-ladder",
    ["1773 created the Governor-General and four colleagues",
     "1781 told the Court revenue was not its business",
     "1784 split the Company, commerce from politics",
     "1786 let one Governor-General override his council",
     "1793 made that override permanent in the office",
     "1858 transferred sovereignty to the Crown"],
    [("opening", "the chapter is fifteen verdicts in the same grammar, said in "
      "order so that every table can be rebuilt from them", "30", 2),
     ("the instrument", "1773, 1781, 1784, 1786, 1793, 1813, 1833, 1853, 1858, "
      "1861, 1892, 1909, 1919, 1935 and 1947, each in one sentence", "85", 4),
     ("the diagram", "the ladder, eight rungs, the arrow upwards", "45 s", 2),
     ("the argument", "a verdict is a cause and an effect in one line, and the "
      "recital works because the sequence is the argument: each instrument "
      "answers the defect the one before it created", "105", 4),
     ("the close", "three passes, the verdicts, the dates, then the two "
      "together, and the tables come back with them", "30", 3)],
    250, "s29")

B["p3-s30"] = block(
    "the ten mark answer on coverage",
    "Show the working: which source supplied which section, and what is still "
    "thin? (10)",
    10,
    "answers the ledger and names the gaps rather than hiding them",
    "ch01-bh-ledger",
    ["Laxmikanth ch 1 gives the features of every Act",
     "ch 4 gives the borrowing ledger from 1935",
     "ch 42 and ch 39 give the Fifth and Sixth Schedules",
     "the Sonthal Parganas Act, XXXVII of 1855",
     "the gaps are named in the sheet, not left out",
     "a coverage ledger is the chapter showing its working"],
    [("opening", "a chapter that claims to cover everything should be able to "
      "show which source sits behind which section", "25", 1),
     ("the instrument", "the ledger of sources, blueprints, figures and data "
      "sets, each with the section it lands in, and the status of each", "70", 3),
     ("the diagram", "the demand ledger, demand against answer", "45 s", 2),
     ("the argument", "a ledger is only worth keeping if it records what is "
      "thin, so the open items stay in it with the section they belong to, and "
      "the reader can see the edge of the work", "80", 3),
     ("the close", "coverage is a claim about the past and a list of debts, and "
      "the second half is the useful one", "25", 1)],
    200, "s30")

# ------------------------------------------------------------------ placement
PLACE = {
    "p2-s4": ("polity/book/src/01b-company-rule.html", "p2-s5"),
    "p3-s22": ("polity/book/src/01c-crown-and-transfer.html", "p3-s23"),
    "p3-s25": ("polity/book/src/01c-crown-and-transfer.html", "p3-s26"),
    "p3-s26": ("polity/book/src/01c-crown-and-transfer.html", "p3-s27"),
    "p3-s27": ("polity/book/src/01c-crown-and-transfer.html", "p3-s28"),
    "p3-s28": ("polity/book/src/01c-crown-and-transfer.html", "p3-s29"),
    "p3-s29": ("polity/book/src/01c-crown-and-transfer.html", "p3-s30"),
    "p3-s30": ("polity/book/src/01c-crown-and-transfer.html", "p3-s31"),
}


def place_before(src, next_sid):
    for m in re.finditer(r"<h2\b", src):
        if f'id="{next_sid}"' in src[m.start():m.start() + 400]:
            return src.rfind("\n", 0, m.start()) + 1
    return -1


def main():
    placed = 0
    for sid, (path, nxt) in PLACE.items():
        src = open(path, encoding="utf-8").read()
        if f'id="byhand-{sid.split("-")[1]}"' in src:
            print(f"{sid} already holds a block, skipped", file=sys.stderr)
            continue
        at = place_before(src, nxt)
        if at < 0:
            print(f"{sid}: no place found before {nxt}", file=sys.stderr)
            continue
        src = src[:at] + B[sid] + "\n" + src[at:]
        open(path, "w", encoding="utf-8").write(src)
        placed += 1
    print(f"{placed} block(s) placed")
    return 0


if __name__ == "__main__":
    sys.exit(main())
