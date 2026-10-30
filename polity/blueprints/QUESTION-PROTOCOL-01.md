# Questions, one file per round, answered in the publisher's own branch

**Planner, 1 November 2026. This replaces the drip of questions in chat. From this commit, an implementor asks in a file, once, in a block, and the publisher answers in a file, in their own branch.**

## 1. Why this exists

**A question asked in chat arrives alone, gets answered alone, and leaves no record.** Three things went wrong this way already: "R3 item 4" was defined nowhere, the 57 images were asked about twice, and a plate standard was quoted from a message that no later round could read. **A ruling that lives only in a chat message is not an instruction.**

## 2. The asking side, the implementor

**One file per round, in the implementor's own branch:** `polity/audit/QUESTIONS-<ROUND>-01.md`, for example `QUESTIONS-R3-01.md`.

**Written after the round's changes are committed**, so the file carries the sha it was written against.

**Every question carries eight fields and no fewer:**

| Field | Rule |
|---|---|
| `id` | `Q-R3-01`, incrementing, never reused |
| `sha` | the commit the question was measured against |
| `question` | one sentence, ending in a question mark |
| `evidence` | file and line, or a number with the command that produced it |
| `options` | the two or three answers the implementor can see, each with its consequence |
| `default` | **what the implementor will do if no answer arrives** |
| `blocking` | `blocking` or `not blocking`, and what exactly it stops |
| `needed by` | the item or round that cannot proceed |

**The rules of asking:**

1. **Ask once, in one file, at the end of the round.** Never one question per message.
2. **At most three questions may be `blocking` in a round.** A fourth blocking question means the round was not ready.
3. **Every question carries a default**, so an unanswered question never stops the work. The work continues on the default and the report marks it `assumed, see Q-R3-01`.
4. **A question that the work order already answers is not asked.** The file names the section that answers it and closes the question in the same line.
5. **Never ask the publisher for a credential, a login, or a file that is not in the repository.**

## 3. The answering side, the publisher

**The answer file lives in the publisher's branch:** `polity/audit/ANSWERS-<ROUND>-01.md`. The reply carries **the same ids**, so question and answer are joined by id and not by prose.

**Every answer carries five lines:**

| Line | Rule |
|---|---|
| `id` | the question's id, unchanged |
| `verdict` | `yes`, `no`, `do this instead`, or `defer` |
| `ruling` | one sentence that stands alone, in the vocabulary already ruled |
| `reason` | one sentence, or `none` |
| `authority` | the ruling file and section that now carries it, or `new: this file` |

**An answer that settles a principle also lands in a ruling file**, so the next round reads the ruling and not the answer.

## 4. How the implementor reads an answer

```
git fetch origin arena/<the publisher's branch>
git show <sha>:polity/audit/ANSWERS-R3-01.md
```

**Never merge, never check out, never push to it.** The answers are read by `git show`, the same way every other planner document is read.

**When an answer arrives:**

1. Apply it in the next commit, not in an amend of the old one.
2. Mark the question `applied at <sha>` **in the same file**, so the question file is a ledger and not an inbox.
3. If an answer contradicts the work order, **the answer wins and the implementor says so in the report**, because a silent contradiction is how two standards end up in one book.

## 5. Who may answer

**The publisher answers, and the planner answers where the publisher has delegated a judgement.** Both answer the same way, in a file. **Where the two disagree, the publisher's answer wins and the planner corrects its own document in the same commit.**

## 6. The vocabulary an answer must use, so it cannot be misread

An answer is one of these shapes and no other:

- **`yes, do it`**
- **`no, and the reason is ...`**
- **`do this instead: ...`**
- **`defer to <ROUND>, because ...`**
- **`that is already ruled in <file> section <n>`**

**"Let us discuss" is not an answer**, and a question that receives it stays open with its default applied.

## 7. The prompt that starts the exchange

**The small prompt carries three things and nothing else:** the repository, the branches with their commits, and the two file paths, `QUESTIONS-<ROUND>-01.md` on the implementor's branch and `ANSWERS-<ROUND>-01.md` on the publisher's. **The detail is in this file and in the work order, and the prompt points at them.**

## 8. What this fixes, in one line each

- **The drip ends.** One file, one moment, all questions at once.
- **No round waits on the publisher.** Every question carries a default.
- **The record survives the chat.** The answer is a file with an id and a ruling.
- **The next round starts from the ruling**, not from a memory of the message.
- **The auditor can check the answers against the work order**, because both are in the repository at known commits.
