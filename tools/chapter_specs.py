#!/usr/bin/env python3
"""Chapter specs for the shelf miner, one entry per chapter.

`extract_chapter.py` used to hold chapter 03's subtopics as a literal, which
meant exactly one chapter could be mined. This module is the home for every
chapter's spec, so adding a chapter is a data change and not a code change.

A spec is:

    title      what the chapter is called
    question   the one question the chapter answers
    anchors    a passage must match one of these as well as a topic pattern,
               which is what stops a bare "secular" from flooding the corpus
    topics     [(slug, human name, patterns)]

Patterns are case-insensitive regex. Write them tight: a pattern that matches
one word in every book is worse than no pattern at all.
"""

SPECS = {
    '05': dict(
        title='05 · The Preamble',
        question='What does the Preamble do, what may be done to it, and what does it now say?',
        anchors=[
            r'preamble', r'we,? the people', r'objectives resolution',
            r'sovereign.{0,40}(socialist|democratic|republic)',
            r'42nd amendment', r'basic structure',
        ],
        topics=[
            ('text', 'The text, and the parts it is made of', [
                r'we,? the people of india', r'solemnly resolved', r'sovereign democratic republic',
                r'socialist secular democratic republic', r'justice,? social,? economic',
                r'liberty of thought', r'equality of status', r'fraternity assuring',
                r'dignity of the individual', r'unity and integrity',
                r'in our constituent assembly', r'twenty-sixth day of november']),
            ('origins', 'Where the Preamble came from: the Objectives Resolution and the world', [
                r'objectives resolution', r'13 december 1946', r'22 january 1947',
                r'nehru.{0,60}(resolution|objectives)',
                r'borrow.{0,40}(preamble|constitution)', r'french revolution',
                r'russian revolution', r'irish', r'u\.?s\.? constitution',
                r'american constitution']),
            ('words', 'The keywords: sovereign, socialist, secular, democratic, republic, integrity',
             [
                 r'\bsovereign', r'\bsocialist', r'\bsecular', r'\bdemocratic\b', r'\brepublic',
                 r'integrity of the nation', r'mixed economy', r'welfare state',
                 r'positive secularism', r'principled distance']),
            ('status', 'Is it part of the Constitution, does it give power, can it be enforced', [
                r'berubari', r'kesavananda', r'keshavananda', r'lic of india',
                r'consumer education', r'part of the constitution',
                r'source of (substantive )?power', r'not enforceable', r'aid to interpretation',
                r'key to (open )?the mind']),
            ('amendment', 'The 42nd Amendment, and what may be done to a Preamble', [
                r'42nd amendment', r'forty-second amendment', r'article 368',
                r'basic structure', r'preamble.{0,40}amend', r'amend.{0,40}preamble',
                r'minerva mills', r'swamy.{0,60}preamble', r'upadhyay']),
            ('interpretive', 'How courts have used it', [
                r'maneka gandhi', r'minerva mills', r'bommai', r'secularism.{0,40}basic structure',
                r'preamble.{0,40}(interpret|read)', r'golden thread', r'identity card',
                r'palkhivala']),
            ('socialist', 'Socialism in the Indian sense, and Article 39(b)', [
                r'socialist pattern', r'directive principles', r'article 39', r'39\(b\)',
                r'material resources', r'property owners', r'concentration of wealth']),
            ('hindi', 'The Hindi text, and Article 394A', [
                r'394a', r'58th amendment', r'hindi (version|translation)',
                r'authoritative text.{0,40}hindi', r'हम भारत के लोग']),
            ('current', 'Constitution Day, the seventy-fifth year, and the political argument', [
                r'constitution day', r'samvidhan divas', r'26 november 2015',
                r'75 years', r'seventy-five years', r'samvidhan hatya',
                r'preamble.{0,60}(petition|challenge|supreme court)']),
            ('exam', 'The examination: what is asked, and the traps', [
                r'preamble.{0,40}(question|mcq|prelims)', r'which of the following.{0,80}preamble',
                r'preamble is not', r'preamble can be amended', r'preamble.{0,20}once']),
            ('critique', 'The gap between the promises and the record', [
                r'fraternity.{0,60}(fail|weak|absent)', r'dignity.{0,40}(violat|denied)',
                r'promises.{0,40}(constitution|preamble)', r'preambular promises']),
        ]),
}
