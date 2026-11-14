# Prompts

**29 files. One per chapter. Each is a complete prompt  -  open it, copy the whole thing, paste it into any AI with web access.**

Nothing else is needed. The file explains the project, the reader, the method, the sources to search, the format to return, the SVG rules, and the checks the answer must pass. It does not refer to any other document.

```
01-historical-background.md      …   27-administration-governance.md
```

| Also here | What it is |
|---|---|
| `responses/` | **Put the answers here.** Same filename as the prompt |
| `_kit/` | The machinery, not for sending: the template the prompts are generated from, a worked example answer, an audit prompt for finished chapters, and the index |

## Running one

1. Open `08b-equality-and-freedom.md`.
2. Copy **everything**, from the title to the last line.
3. Paste into the model. Add one line if you like: *"Now produce the answer, following section 8 exactly."*
4. Save the reply in `responses/` as `08b-equality-and-freedom.md`.

If the model truncates, ask it to continue from the last completed section  -  the eleven sections are numbered, so it is easy to see where it stopped.

## What each prompt asks for

- **Section 3**  -  the chapter's causal chain to expand (problem → instrument → consequence → new problem), the topics and subtopics, the provisions to quote, the judgments to dossier, the numbers to verify.
- **Section 4**  -  current affairs in two windows: 2020 - 2024 settled, 2024 to today live.
- **Section 5**  -  the Madhya Pradesh panel, eight fixed slots.
- **Section 6**  -  the nine-part judgment dossier, including **both sides' arguments** and the dissent.
- **Section 7**  -  exactly where to search, in what order.
- **Section 8**  -  the eleven sections the answer must contain.
- **Section 9**  -  SVG rules, with a template.
- **Section 10**  -  the claim blocks, so every fact can be checked.
- **Section 11**  -  the rules, and the seven ways answers fail.

## Which to run first

**08b** (equality and freedom  -  the thinnest chapter in the course) · **10** (amendment and basic structure  -  the spine) · **13** (Parliament  -  the worst words-per-topic ratio).

Run one, look at what comes back, and adjust before running the rest. If a model gives a thin answer, quote its own GAPS section back and ask for the missing categories by name.

## Regenerating

Do not hand-edit these files  -  they are generated:

```
python3 tools/make_prompts.py
```

Chapter content: `tools/chapter_data_a.py` (01 - 10), `_b.py` (11 - 20), `_c.py` (21 - 27). Protocol: `_kit/_TEMPLATE.md`.
