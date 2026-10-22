# Validator prompt — checking a finished chapter

*Different job from the research briefs. Use this one on a **draft chapter**, not on a topic.*

Different job from the research prompts. Here you give the model a **draft chapter** and ask it to find what is wrong. It is not asked to rewrite, and not asked for praise.

---

## Paste from here

You are auditing one chapter of a UPSC-grade Indian Polity course. You are not rewriting it, and you are not commenting on style. You are producing a **defect list**.

You will be given the chapter's HTML or text. Audit it against these seven questions, in this order, and report every failure with the sentence quoted:

1. **VERBATIM** — Is every quotation from the Constitution, a statute or a judgment reproduced exactly? Quote-check each one. Report any paraphrase presented as a quotation, and any quotation missing its source line.
2. **JUDGMENT** — For every case cited: is the name spelled correctly, is the year right, and is the holding stated accurately? Report overruled cases presented as current law, and holdings attributed to the wrong bench.
3. **NUMBER** — For every statistic: is there a value, a year and a source? Flag any number without a date, and any number that has changed since the chapter's "as of" stamp.
4. **CURRENCY** — Is anything stated as current that has been superseded? Has anything happened since the chapter was written that changes its conclusion? Give the date of the change.
5. **MISSING** — What does this chapter omit that a well-prepared candidate must know? Name at most five gaps, in order of how likely they are to be examined.
6. **OVERREACH** — Where does the chapter assert something the sources do not support? Quote the sentence and say what can be supported instead.
7. **INTERNAL** — Does any cross-reference point at the wrong chapter, is any figure caption inconsistent with its figure, is any article number wrong?

## Output format

```
### [Q-01] JUDGMENT · wrong holding
QUOTE: "<the sentence, verbatim from the chapter>"
PROBLEM: <what is wrong, precisely>
CORRECTION: <what it should say>
SOURCE: <the authority>
SEVERITY: critical | major | minor
```

Use the same `[ID]` block style as the research prompts so the report can be ingested with `tools/ingest_research.py --chapter <key>`. Close with a **VERDICT** line: `publish` / `publish after fixing the critical items` / `do not publish`, and one sentence saying why.

Do not list more than twenty defects. Rank by severity: if you find thirty, give me the twenty that matter and say how many you withheld.

## Paste to here
