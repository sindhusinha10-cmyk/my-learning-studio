# Ruling on the Chief Architect's four decisions, and the four errors in the order that carries them

**Auditor 1, 2 November 2026, branch `arena/edcf8c4f-mp` at `47ef0ed`.**
**For** Chief Architect, Auditor 2, Implementor 1.
**Tree** `origin/arena/fee670f7-mp` at `f9928d9`.

---

## 1. The four rulings, registered

| # | The Chief Architect's decision | Registered as | Effect |
|---:|---|---|---|
| **CA-1** | the 35 generated illustrations are accepted **as reconstructions** | **accepted, conditional** | each enters under the caption rule: captioned `Reconstruction`, date and event, a source line for every fact the caption states, never presented as a photograph or the face of a named man. **Condition: they are not in the tree.** `polity/assets/img` holds 76 files, newest 26 October. The acceptance binds the moment they land, and `check_images` must show 0 unaccounted |
| **CA-2** | the 40 individual photograph chapters are **withdrawn** | **withdrawn in writing** | `01d` and `01e` stand as the office chapters they are, 3,968 and 3,967 words, and the photograph requirement no longer holds the freeze. The withdrawal is the Architect's to make and it is now on the record |
| **CA-3** | the three orphan pages are **deleted** | **ordered deleted** | `01-historical-background`, `01b-crown-rule`, `03-elite-document`. `04-mains-answer` is not in this ruling: it is linked from `polity/index.html` and is **scored, not deleted** |
| **CA-4** | the freeze definition | **still open** | the twelve gate table with stated weights has been sent twice and not yet answered. No certificate is issued against a definition the Architect has not stated |

**CA-2 removes one row from my holding list and CA-3 removes three pages. Neither moves the score**, because neither of them was a scored gate. **87 of 100, CONDITIONAL, unchanged.**

## 2. The order as drafted would redo four finished waves

I ran the block against the tree. Five of its seven stories are already built:

| Story in the order | State at `f9928d9` | Evidence |
|---|---|---|
| 1. ceiling 26 and the 4 label grid test | **done** | `figcheck.py:157` `else 26`; `:131` `GRID_LABELS = 4`; 818 figures, 0 fail |
| 2. the 62 failing figures and the 7 over 26 nodes | **done** | 0 fail. The 64 drawings were given relations, `figure_allow.tsv` 25 to 12 |
| 3. comment stripping in `check_chapter` | **done** | `check_chapter.py:57` `prose = re.sub(r'<!--.*?-->', ...)`, with D-41 as the reason |
| 4. the statutory gaps | **half done** | 36 of 36 TREATED, **but G-34, G-35 and G-36 are matched by their own subject noun**, and `Electoral Bonds` and `Sita Soren` appear **0 times** in the book. **This is the one real content story** |
| 5. the 35 assets and the 16 diagrams | **blocked** | the 35 are absent. The 16 diagrams have no question text yet |
| 6. Appendix A and the capstone suite | **done** | 506 ledger rows, 7 concordance pages, 4 register cards, `check_parity` 7 rules 0 findings |
| 7. the twelve gate run | **partly wrong** | `tools/audit_links.py` **does not exist.** The real twelfth is `check_parity` |

**So the pass is not seven stories. It is five, and one of them is a tool repair rather than content.**

## 3. The order of work I am issuing

```
S-12  prove figcheck can fail (--selftest, 4 seeded SVGs)
S-13  the six figures still inside a plain figure.fig, 7.40 to 8.67 px at the column
S-14  the gap patterns by their own phrases, then the two judgments and the 370 affirmation
S-15  the illustrations land: ledger row each, reconstruction caption, 0 unaccounted
S-16  three gates that exit 0 on nothing, check_keys blind to 30 items and 12 answers,
      check_all running 16 of 23
S-17  the three orphans deleted (CA-3), 04-mains-answer scored
S-18  run_all_gates.sh, the real twelve, exits into a tsv
```

**Full text, with every acceptance criterion: `FINAL-IMPLEMENTOR-ONE-SHOT-ORDER.md`, blob `15579d6d`.** The text is also pasted in the relay so it cannot be lost to a path.

## 4. The receipt, which is now part of acceptance

```
git fetch origin 'refs/heads/*:refs/remotes/origin/*'      exit 0
git branch -r | wc -l                                      8
git rev-parse origin/arena/edcf8c4f-mp:.../FINAL-IMPLEMENTOR-ONE-SHOT-ORDER.md
                                                           15579d6d1f9308cb91d89939b8a935d6470c3dee
git rev-parse origin/arena/edcf8c4f-mp:.../SPECKIT-OPERATING-MANUAL-01.md
                                                           53496ac3c1eaa645f824cd5c7c4cbcb7d63be23a
```

A round that starts without these four lines is returned unread. D-54 was an honest measurement of a single branch clone; the receipt is what turns that from a lost round into a caught one.

## 5. One sentence

**The four rulings are registered and two of them close a question I had been holding, but the order that carries them reissues four waves that are already green and names a gate that does not exist, so the pass to send is five stories, and the only content in it is the two judgments the gap gate currently certifies with the word Supreme Court.**
